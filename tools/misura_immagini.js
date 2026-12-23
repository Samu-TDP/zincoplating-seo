// Misura in Chrome le immagini di ogni pagina: dimensione mostrata, file scaricato, peso trasferito.
// Uso: NODE_PATH=<node_modules con puppeteer-core> node tools/misura_immagini.js <elenco_url.json> <output.json> [filtro]
const fs = require("fs"), pp = require("puppeteer-core");
const [urls, out] = [JSON.parse(fs.readFileSync(process.argv[2])), process.argv[3]];
const VIEW = { mobile: { width: 412, height: 823, deviceScaleFactor: 1.75, isMobile: true, hasTouch: true }, desktop: { width: 1350, height: 940, deviceScaleFactor: 1 } };
(async () => {
  const br = await pp.launch({ executablePath: process.env.CHROME || "C:/Program Files/Google/Chrome/Application/chrome.exe", headless: true, args: ["--disable-gpu"] });
  const jobs = urls.flatMap(u => Object.keys(VIEW).map(v => [u, v])), res = [];
  const worker = async () => {
    while (jobs.length) {
      const [u, v] = jobs.shift(), ctx = await br.createBrowserContext(), p = await ctx.newPage();
      const net = [], errs = [];
      try {
        await p.setViewport(VIEW[v]);
        p.on("pageerror", e => errs.push(String(e).slice(0, 150)));
        p.on("response", async r => { if (r.request().resourceType() === "image" && !r.url().startsWith("data:")) net.push({ url: r.url(), status: r.status(), kb: +(r.headers()["content-length"] || 0) / 1024 }); });
        await p.goto(u + "?v=" + Date.now(), { waitUntil: "load", timeout: 60000 });
        // scorre la pagina per far partire le immagini differite
        await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 500) { scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); } });
        await p.waitForNetworkIdle({ idleTime: 500, timeout: 8000 }).catch(() => {});
        const imgs = await p.evaluate(() => [...document.images].map(i => { const b = i.getBoundingClientRect(); return { src: i.currentSrc || i.src, w: Math.round(b.width), h: Math.round(b.height), nw: i.naturalWidth, nh: i.naturalHeight, sizes: i.sizes, alt: i.alt, lazy: i.loading, zone: i.closest(".fusion-tb-header") ? "header" : i.closest(".fusion-tb-footer") ? "footer" : "main" }; }));
        res.push({ url: u, view: v, imgs, net, errs });
      } catch (e) { res.push({ url: u, view: v, error: String(e) }); }
      await ctx.close();
    }
  };
  await Promise.all(Array.from({ length: 5 }, worker));
  await br.close();
  fs.writeFileSync(out, JSON.stringify(res));
  console.log("pagine misurate:", res.length, "errori:", res.filter(r => r.error).length);
})();
