# Hosting Web Development 101

Edit README.md for both GitHub and the website. The website uses Python 3.9+ and Pandoc 3 to turn that file into one static page. The build checks local links, lesson order and duplicate IDs. No npm or Python packages are needed.

Run from the repository root in a clean checkout.

```sh
python3 tools/draw.py
python3 tools/build.py
python3 -m http.server 8088 --bind 127.0.0.1 --directory site
```

Open [the local course](http://127.0.0.1:8088/). Port 8088 leaves the chapter 4 server free to use 8080. Try searching for a term in the chapter menu, opening a diagram, copying a command and following the next chapter link. Stop with Ctrl+C.

## Static deployment

Publish only the contents of a fresh `site/` to a static host. Preserve the directory structure. The site uses relative URLs, local CSS and JavaScript, and no tracking or remote fonts. The local exercises still run on the learner's computer. The course makes no live requests to their lab servers unless they follow a link.

For an Nginx deployment at webdev101.linuxforme.com, point DNS at the server, configure the virtual host with its own document root and HTTPS certificate, then copy the site contents into that root. The following location belongs inside the configured server block.

```nginx
location / {
    try_files $uri $uri/ =404;
}
```

Use index.html as the default document. Serve SVG as image/svg+xml and JavaScript as text/javascript or application/javascript. Check the homepage, an SVG and a deep link such as /#django over HTTPS. Keep the previous site directory available for rollback. No DNS changes or uploads happen during the build.

## Diagram sources

Edit tools/draw.py and rerun it before building. Commit the regenerated SVGs so GitHub displays the same illustrations as the website.
