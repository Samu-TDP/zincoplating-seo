"""Client minimo per l'area admin di WordPress (sessione con cookie + nonce REST).

Le credenziali NON stanno in questo file: si leggono da variabili d'ambiente
WP_USER / WP_PASS solo al login. La sessione viene salvata in un file cookie
fuori dal repository (variabile WP_COOKIES) e chiusa con `python wp.py logout`.

Uso:
  WP_USER=... WP_PASS=... WP_COOKIES=/percorso/temp/cookies.txt python wp.py login
  WP_COOKIES=... python wp.py get "/wp/v2/plugins"
  WP_COOKIES=... python wp.py logout
"""
import http.cookiejar
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

SITE = "https://www.zincoplating.eu"
UA = "Mozilla/5.0 (JEToP SEO audit)"


def _opener():
    jar = http.cookiejar.MozillaCookieJar(os.environ["WP_COOKIES"])
    if os.path.exists(jar.filename):
        jar.load(ignore_discard=True, ignore_expires=True)
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    op.addheaders = [("User-Agent", UA)]
    return op, jar


def login():
    op, jar = _opener()
    op.open(SITE + "/wp-login.php", timeout=30).read()  # imposta il test cookie
    data = urllib.parse.urlencode({
        "log": os.environ["WP_USER"], "pwd": os.environ["WP_PASS"],
        "wp-submit": "Accedi", "redirect_to": SITE + "/wp-admin/", "testcookie": "1",
    }).encode()
    html = op.open(SITE + "/wp-login.php", data, timeout=30).read().decode("utf-8", "replace")
    ok = any(c.name.startswith("wordpress_logged_in_") for c in jar)
    jar.save(ignore_discard=True, ignore_expires=True)
    if not ok:
        err = re.search(r'id="login_error"[^>]*>(.*?)</div>', html, re.S)
        sys.exit("LOGIN FALLITO: " + (re.sub("<[^>]+>", " ", err.group(1)).strip() if err else "nessun cookie di sessione"))
    print("login ok")


def nonce(op):
    return op.open(SITE + "/wp-admin/admin-ajax.php?action=rest-nonce", timeout=30).read().decode().strip()


def rest(method, path, body=None):
    op, jar = _opener()
    req = urllib.request.Request(SITE + "/wp-json" + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None)
    req.add_header("X-WP-Nonce", nonce(op))
    req.add_header("Content-Type", "application/json")
    try:
        with op.open(req, timeout=60) as r:
            return r.status, dict(r.headers), json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read().decode("utf-8", "replace")


def get_all(path):
    """GET paginato: restituisce tutti gli elementi di una collezione REST."""
    out, page = [], 1
    sep = "&" if "?" in path else "?"
    while True:
        st, hd, data = rest("GET", f"{path}{sep}per_page=100&page={page}")
        if st != 200:
            raise RuntimeError(f"{st} {path}: {str(data)[:300]}")
        out += data
        if page >= int(hd.get("X-WP-TotalPages", 1)):
            return out
        page += 1


def admin_page(path):
    op, _ = _opener()
    return op.open(SITE + "/wp-admin/" + path, timeout=60).read().decode("utf-8", "replace")


class _PostForm(__import__("html.parser").parser.HTMLParser):
    """Raccoglie i campi del form#post dell'editor classico come lo invierebbe il browser."""

    def __init__(self):
        super().__init__()
        self.inside, self.fields, self.ta, self.sel, self.opts, self.action = False, [], None, None, [], None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "form" and a.get("id") == "post":
            self.inside, self.action = True, a.get("action")
        if not self.inside or "disabled" in a:
            return
        name = a.get("name")
        if tag == "input" and name:
            t = (a.get("type") or "text").lower()
            if t in ("submit", "button", "image", "file", "reset"):
                return
            if t in ("checkbox", "radio") and "checked" not in a:
                return
            self.fields.append((name, a.get("value", "on" if t in ("checkbox", "radio") else "")))
        elif tag == "textarea" and name:
            self.ta = [name, ""]
        elif tag == "select" and name:
            self.sel, self.opts = [name, "multiple" in a], []
        elif tag == "option" and self.sel:
            self.opts.append((a.get("value", ""), "selected" in a))

    def handle_data(self, data):
        if self.ta:
            self.ta[1] += data

    def handle_endtag(self, tag):
        if tag == "form" and self.inside:
            self.inside = False
        elif tag == "textarea" and self.ta:
            self.fields.append((self.ta[0], self.ta[1].removeprefix("\n")))
            self.ta = None
        elif tag == "select" and self.sel:
            chosen = [v for v, s in self.opts if s] or ([] if self.sel[1] else [v for v, _ in self.opts[:1]])
            self.fields += [(self.sel[0], v) for v in chosen]
            self.sel = None


def read_form(post_id):
    """Campi del form di modifica (lista di coppie nome/valore) e URL di invio."""
    p = _PostForm()
    p.feed(admin_page(f"post.php?post={post_id}&action=edit"))
    return p.fields, urllib.parse.urljoin(SITE + "/wp-admin/", p.action or "post.php")


def save_form(post_id, raw_content, overrides):
    """Salva come il pulsante Aggiorna, ma con il contenuto esatto di REST (l'editor classico
    altrimenti riscrive <p>/<br />). overrides: {nome campo: nuovo valore}."""
    fields, action = read_form(post_id)
    missing = set(overrides) - {n for n, _ in fields}
    if missing:
        raise RuntimeError(f"campi assenti nel form di {post_id}: {missing}")
    data = [(n, raw_content if n == "content" else overrides.get(n, v)) for n, v in fields] + [("save", "Aggiorna")]
    op, _ = _opener()
    with op.open(action, urllib.parse.urlencode(data).encode(), timeout=90) as r:
        return r.status, r.geturl()


def logout():
    op, jar = _opener()
    html = admin_page("")
    m = re.search(r'wp-login\.php\?action=logout&amp;_wpnonce=([a-f0-9]+)', html)
    if m:
        op.open(SITE + "/wp-login.php?action=logout&_wpnonce=" + m.group(1), timeout=30).read()
    os.remove(jar.filename)
    print("logout ok, cookie eliminati")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "login":
        login()
    elif cmd == "logout":
        logout()
    elif cmd == "get":
        st, _, data = rest("GET", sys.argv[2])
        print(st)
        print(json.dumps(data, ensure_ascii=False, indent=1) if not isinstance(data, str) else data)
