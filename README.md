# Web Development 101

What happens between typing a web address and seeing a list of products?

This short course began in 2023 when a father and daughter explored that question together on the GNU/Linux command line.

- **Front to Back (F2B)** — Follow a request from the browser to the server.
- **Back to Front (B2F)** — Start with a row in PostgreSQL and use Python and Django to make it available to the browser.

The two paths meet at an API, where the browser asks for products and the server returns data.

## 1. Start in the terminal

Open a terminal. The shell is the program inside it that reads your commands.
Type each command on its own line and press Enter. No programming experience is required.

Run `pwd` to print the directory you are in. Run `ls` to list its contents.
You will use a separate directory for the web server later.

## 2. Find an address with DNS · F2B

A domain name is easy to remember. Computers use IP addresses to reach each other.
Use `dig` to ask the Domain Name System (DNS) for an IPv4 address.

```sh
dig linuxforme.com
```

Look for `ANSWER SECTION`. In a row marked `A`, the last field is an IPv4 address.
The address can change, and a name can have several addresses.

Ask the same question with less output.

```sh
dig +short linuxforme.com
```

Try `example.com` as well. If you see no address, run the full command again and check the status near the top.

If your shell reports `dig: command not found`, Debian and Ubuntu provide it in the `dnsutils` package. You can also continue with the local experiment below.

## 3. See an HTTP request and response · F2B

A browser acts as a **client**. It sends a request to a **server**, which replies with a status, headers and usually a body. HTTP defines how they exchange these messages.

A port tells the client which service to contact. HTTP normally uses port 80 and encrypted HTTPS uses 443. For this experiment, use port 8080 on your own computer.

### Serve one page

You need Python 3 and curl. Check both tools before starting.

```sh
python3 --version
curl --version
```

Create a new directory and enter it. If the name already exists, choose another unused name for both commands.

```sh
mkdir webdev101-lab
cd webdev101-lab
```

Use `printf` to write a heading. The `>` sends the output to a file and replaces any previous contents. Use `cat` to read it back.

```sh
printf '%s\n' '<h1>Web Development 101</h1>' > index.html
cat index.html
```

Start Python's built-in development server in this directory. Binding it to `127.0.0.1` keeps it accessible only on this computer.

```sh
python3 -m http.server 8080 --bind 127.0.0.1
```

Leave this terminal open. Visit [http://127.0.0.1:8080/](http://127.0.0.1:8080/) in your browser. You should see the heading. Look back at the terminal for a line containing `GET /`.

### Inspect the response

Open a second terminal. Use `curl` to request the same page. The lowercase `-i` includes the response headers.

```sh
curl -i http://127.0.0.1:8080/
```

Find `200 OK`, then `Content-Type`, then the HTML after the blank line. The browser displayed a heading. Here you can see the text it received.

Now request a file that does not exist. Uppercase `-I` sends a HEAD request, which asks for headers without the body.

```sh
curl -I http://127.0.0.1:8080/missing
```

A `404` means the server answered but could not find that resource.

**Try it.** In the first terminal press Ctrl+C to stop the server. Repeat the last curl command. What changed?

This time curl should report a connection failure. With no server listening, there is no HTTP response and therefore no status code.

## Coming next

Follow a product list from a JSON file into a page with JavaScript. Then build the same list from PostgreSQL, expose it through Django and read it from Vue and Angular.

## License

[GNU General Public License v3](LICENSE)
