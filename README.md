# Web Development 101

What happens between typing a web address and seeing a list of products?

This short course began in January 2021, when a father and daughter explored that question together on the GNU/Linux command line.

- **Front to Back (F2B)** — Follow a request from the browser to the server.
- **Back to Front (B2F)** — Start with a PostgreSQL row and export a snapshot. Later, serve live data from SQLite with Django.

The two paths meet at an API, where the browser asks for products and the server returns data.

<a id="architecture"></a>

## Architecture

![Course paths from DNS to HTTP, PostgreSQL snapshots to JavaScript, and SQLite through Django to Angular or Vue](diagrams/architecture.svg)

[Open the full map](diagrams/architecture.svg) · [HTTP](#http) · [Snapshot](#b2f-3) · [Python API](#b2f-4) · [Live catalogue](#django) · [Glossary](#glossary)

Teal marks client tools and web pages, sage marks data sources, lilac marks responses and APIs, and ochre marks programming logic. Follow one row at a time. Chapters 15 and 16 use copies of the snapshot until chapter 18 switches both clients to Django.

## ROADMAP

The chapter numbers give the reading order. The labels identify steps on three paths. **F2B** follows the client, **B2F** follows the data from the database, and **PL** covers programming logic. Angular and Vue share one step because they perform the same job.

1. [Introduction to web development and the terminal](#intro)
2. [DNS resolution with dig](#f2b-1) [F2B - 1]
3. [HTTP protocol](#http) — status codes, methods and standard ports
4. [HTTP requests](#requests)
   - [Telnet](#f2b-2) [F2B - 2]
   - [curl](#f2b-3) [F2B - 3]
   - [Local Python web server and plain HTML](#f2b-4) [F2B - 4]
5. [Program organisation and structure](#pl-1) [PL - 1]
6. [Variables](#pl-2) [PL - 2] — booleans, integers, floats, strings, lists and objects
7. [Relational database management systems (RDBMS)](#rdbms)
8. [PostgreSQL administration](#b2f-1) — start, stop and connect [B2F - 1]
9. [Operations](#pl-3) [PL - 3] — arithmetic and comparisons
10. [SQL](#b2f-2) [B2F - 2]
    - Define tables (DDL) with `CREATE TABLE` and `ALTER TABLE`
    - Read and change data with `SELECT`, `INSERT`, `UPDATE` and `DELETE`
11. [Flow control](#pl-4) [PL - 4] — conditions (if, else if, else) and loops (for, while, do while)
12. [Simulate the server side with shell scripts](#b2f-3) [B2F - 3]
13. [AJAX requests with plain JavaScript](#f2b-5) [F2B - 5]
14. [Scope](#pl-5) [PL - 5] — global and local variables in functions and methods
15. [Angular](#angular) — build a component and add an HTTP service [F2B - 6]
16. [Vue](#vue) — build a component and add an HTTP service [F2B - 6]
17. [A single-file API in plain Python](#b2f-4) [B2F - 4]
18. [Django](#django)
    - Create a project and an API app
    - Introduce Django REST framework
    - [Models, views and serializers](#b2f-5) [B2F - 5]
    - Run migrations with SQLite
    - [Django admin](#b2f-6) [B2F - 6]
    - Cross-Origin Resource Sharing (CORS)
19. [Introduction to binary](#pl-6) [PL - 6]

<a id="intro"></a>

## 1. Introduction to web development and the terminal

[Course map](#architecture) · [Roadmap](#roadmap)

The **frontend** runs in the browser. The **backend** handles requests on the server. An **API** (application programming interface) defines how the two communicate. For example, the frontend can ask for a product list without knowing how the backend stores it.


Open a terminal. The shell is the program inside it that reads your commands.
Type each command on its own line and press Enter. No programming experience is required.

Run `pwd` to print the directory you are in. Run `ls` to list its contents.
You will use a separate directory for the web server later.

<a id="f2b-1"></a>

## 2. Find an address with DNS [F2B - 1]

[Course map](#architecture) · [Roadmap](#roadmap)

![dig asks a resolver for an IPv4 address and receives the available records](diagrams/dns.svg)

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

<a id="http"></a>

## 3. HTTP protocol

[Course map](#architecture) · [Roadmap](#roadmap)

![GET returns a page and HEAD checks a missing path without a response body](diagrams/http.svg)

A browser acts as a **client**. It sends a request to a **server**, which replies with a status, headers and usually a body. HTTP defines how they exchange these messages.

### Status codes

The first digit gives the result category.

| Range | Meaning | Example |
| --- | --- | --- |
| 1xx | Information | 100 Continue |
| 2xx | Success | 200 OK |
| 3xx | Redirection | 301 Moved Permanently |
| 4xx | Client error | 404 Not Found |
| 5xx | Server error | 500 Internal Server Error |

### Methods

A method describes what the client wants to do. GET reads a resource. HEAD asks for the same response without the body. POST submits data for processing, PUT creates or replaces a resource at a chosen address, and DELETE asks to remove it.

### Standard ports

A port tells the client which service to contact. HTTP normally uses port 80 and encrypted HTTPS uses 443. For this experiment, use port 8080 on your own computer.

<a id="requests"></a>

## 4. HTTP requests

[Course map](#architecture) · [Roadmap](#roadmap)

### Set up a local server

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

Leave this terminal open. It will log each request. Use a second terminal for the next two steps.

<a id="f2b-2"></a>

### Type a request with Telnet [F2B - 2]

Telnet lets you type directly into a connection. Use it here only for plain HTTP on your own computer. If `telnet` is unavailable, continue with curl.

```sh
telnet 127.0.0.1 8080
```

Once connected, type these two lines. Press Enter **twice** after the second line. The empty line ends the headers.

```http
GET / HTTP/1.1
Host: 127.0.0.1:8080

```

The first line asks for the root path (`/`). The second identifies the host. Look for `200 OK` and the HTML heading. Python closes the connection after sending the page.

<a id="f2b-3"></a>

### Repeat the request with curl [F2B - 3]

Use `curl` to request the same page. The lowercase `-i` includes the response headers.

```sh
curl -i http://127.0.0.1:8080/
```

Find `200 OK`, then `Content-Type`, then the HTML after the blank line. The text after the blank line is the response body.

Now request a file that does not exist. Uppercase `-I` sends a HEAD request, which asks for headers without the body.

```sh
curl -I http://127.0.0.1:8080/missing
```

A `404` means the server answered but could not find that resource.

<a id="f2b-4"></a>

### See what Python serves [F2B - 4]

Visit [http://127.0.0.1:8080/](http://127.0.0.1:8080/) in your browser. Python serves `index.html` for the directory. The browser displays the heading. Find `GET /` in the server terminal.

In the first terminal, press Ctrl+C to return to the shell in your lab directory. Replace the heading and start the server again.

```sh
printf '%s\n' '<h1>Products</h1>' > index.html
python3 -m http.server 8080 --bind 127.0.0.1
```

The server reads the file on each request. If you edit it from another terminal, you can leave the server running.

Refresh the browser and repeat the curl GET request. Which part of the response changed?

**Try it.** In the first terminal press Ctrl+C to stop the server. Repeat the last curl command. What changed?

This time curl should report a connection failure. With no server listening, there is no HTTP response and therefore no status code.

<a id="pl-1"></a>

## 5. Program organisation and structure [PL - 1]

[Course map](#architecture) · [Roadmap](#roadmap)

A program is a sequence of instructions. Start by writing the steps in ordinary language. This is called **pseudocode**. Read it from top to bottom.

```text
Display the heading "Products"
Display the name "iMac"
Display the name "Keyboard"
```

Predict the order of the three lines. Then try the same sequence in the shell. Each `printf` writes one line to the terminal. The `\n` starts a new line.

```sh
printf 'Products\n'
printf 'iMac\n'
printf 'Keyboard\n'
```

Move the first command to the end and run the sequence again. The shell follows the order you provide, even when the heading ends up below the products.

Next, we will give values names so we can reuse them.

<a id="pl-2"></a>

## 6. Variables [PL - 2]

[Course map](#architecture) · [Roadmap](#roadmap)

A variable gives a value a name. Suppose a shop has three keyboards. We can describe the stock in pseudocode.

```text
Set quantity to 3
Display quantity
Set quantity to 2
Display quantity
```

The same name gives us two different results over time. The **type** of a value tells us what we can do with it.

| Type | Example | Meaning |
| --- | --- | --- |
| Boolean | `true` | Is the product available? |
| Integer | `3` | Units in stock |
| Float | `0.75` | Weight in kilograms |
| String | `"Keyboard"` | Text |
| List | `["Keyboard", "iMac"]` | Items in order |
| Object | `{"name": "Keyboard", "quantity": 3}` | Related values grouped under names |

### Try it in the shell

Assign a name with `=` and no spaces around it. Use `$` to read the value. In the format string, each `%s` takes the next value.

```sh
product=Keyboard
quantity=3
printf '%s in stock: %s\n' "$product" "$quantity"
```

Change only the quantity and print the line again.

```sh
quantity=2
printf '%s in stock: %s\n' "$product" "$quantity"
```

You should see `Keyboard in stock: 2`. Try `product="USB Keyboard"`. Why are the quotes useful here?

The quotes keep the two words together. These shell variables hold text and disappear when you close the shell. How could we keep a whole catalogue between sessions?

<a id="rdbms"></a>

## 7. Relational database management systems (RDBMS)

[Course map](#architecture) · [Roadmap](#roadmap)

![Two products refer to the Apple brand using ID 10](diagrams/relations.svg)

A database keeps data available after your program exits. PostgreSQL is a relational database management system. It organises data in tables and lets us ask questions using SQL (Structured Query Language).

Imagine two tables on paper.

**product**

| id | name | brand_id |
| --- | --- | --- |
| 1 | iMac | 10 |
| 2 | MacBook | 10 |
| 3 | Keyboard | 20 |

**brand**

| id | name |
| --- | --- |
| 10 | Apple |
| 20 | Example Electronics |

A **row** describes one item. A **column** holds one kind of information. Each table uses `id` as its **primary key**, a unique identifier for a row.

Follow `brand_id` from MacBook to the matching `id` in the brand table. You have just looked up its brand. A **foreign key** can enforce that every brand number used by a product exists in the brand table.

**Try it.** If Apple changed its name, how many rows would you edit? Just one in the brand table. Both products still point to brand 10.

<a id="b2f-1"></a>

## 8. PostgreSQL administration

[Course map](#architecture) · [Roadmap](#roadmap)

Use a personal Debian or Ubuntu practice machine with systemd and administrator access. The service commands affect all local PostgreSQL databases. Skip them on a shared machine.

### Install and start

If PostgreSQL is missing, refresh the package list and install the server and command-line client. The `sudo` command runs a single command with elevated privileges. Your password will not appear as you type.

```sh
sudo apt update
sudo apt install postgresql postgresql-client
```

Start the service and check whether it accepts connections.

```sh
sudo systemctl start postgresql
pg_isready
```

Look for `accepting connections`. If you want to practise stopping the service, run `sudo systemctl stop postgresql`, repeat `pg_isready`, then start it again before continuing.

### Connect to PostgreSQL [B2F - 1]

The server manages the data. The client, `psql`, lets you talk to it.

On a fresh installation, create a database login matching your Linux username and give it ownership of a new practice database. Run these setup commands once from your regular account. The shell replaces `$(whoami)` with your username. The `-u postgres` option runs each setup command as the PostgreSQL administrator.

```sh
sudo -u postgres createuser "$(whoami)"
sudo -u postgres createdb --owner="$(whoami)" webdevelopment
```

Connect as yourself. The default local setup on Debian and Ubuntu checks your Linux identity.

```sh
psql -d webdevelopment
```

The prompt should change to `webdevelopment=>`. Ask which database and user you are connected as, then quit with `\q`.

```text
\conninfo
\q
```

You are back in the shell. The database server keeps running.

<a id="pl-3"></a>

## 9. Operations [PL - 3]

[Course map](#architecture) · [Roadmap](#roadmap)

A shop receives two boxes of three keyboards and sells one keyboard. How many remain?

In the shell, `$(( ... ))` evaluates integer arithmetic. Multiplication uses `*` and subtraction uses `-`.

```sh
boxes=2
per_box=3
sold=1
remaining=$((boxes * per_box - sold))
printf 'In stock: %s\n' "$remaining"
```

You should get 5. Try adding a returned keyboard with `echo $((remaining + 1))`. The command prints 6. Check `echo "$remaining"` to see whether the stored value changed.

A **comparison** answers a yes-or-no question. In pseudocode, `remaining > 0` asks whether any keyboards are left. In shell arithmetic, 1 means true and 0 means false.

```sh
echo $((remaining > 0))
echo $((remaining == 5))
echo $((remaining < 3))
```

Expect 1, 1 and 0. Here `==` compares two values. In the first exercise, `=` assigned a value.

**Try it.** Change `sold` to 6, recalculate `remaining` and repeat the comparisons. Which answers change?

<a id="b2f-2"></a>

## 10. SQL [B2F - 2]

[Course map](#architecture) · [Roadmap](#roadmap)

Connect again with `psql -d webdevelopment`. Check `\conninfo` before making changes. Use only the practice database from chapter 8. Run the following examples in order, once. End each SQL statement with a semicolon so psql knows when to send it.

### Define the table

Data definition language (DDL) describes the structure. Start with an integer identifier and a name of up to 64 characters. Then add a quantity column with a default of zero.

```sql
CREATE TABLE product (
    id integer PRIMARY KEY,
    name varchar(64) NOT NULL
);

ALTER TABLE product ADD COLUMN quantity integer NOT NULL DEFAULT 0;
```

Type `\d product` on its own line to inspect the columns. Like `\conninfo`, this is a psql command and needs no semicolon.

### Add and read rows

Data manipulation language (DML) lets us add, change and remove rows. Insert three products, then use SELECT to read them in order.

```sql
INSERT INTO product (id, name, quantity) VALUES
    (1, 'MacBook', 2),
    (2, 'Keyboard', 5),
    (3, 'Test item', 0);

SELECT * FROM product ORDER BY id;
```

The star selects every column. Try asking for just the names of products in stock.

```sql
SELECT name FROM product WHERE quantity > 0 ORDER BY id;
```

The comparison from chapter 9 now runs once for each row. Which product was left out?

### Change and remove rows

Before using UPDATE or DELETE, check which rows match with SELECT. Without a WHERE clause, either command affects every row.

```sql
SELECT * FROM product WHERE id = 1;
UPDATE product SET name = 'iMac' WHERE id = 1;

SELECT * FROM product WHERE id = 3;
DELETE FROM product WHERE id = 3;

SELECT * FROM product ORDER BY id;
```

You should have two rows left. The iMac has quantity 2 and the Keyboard has quantity 5.

### Ask the same question from the shell

Leave psql with `\q`. Use `-c` to send one query and `-t` to omit the column heading and row count.

```sh
psql -d webdevelopment -t -c "SELECT name FROM product ORDER BY id;"
```

The two names are still there. Keep this table for the shell scripting exercise in chapter 12.

<a id="pl-4"></a>

## 11. Flow control [PL - 4]

[Course map](#architecture) · [Roadmap](#roadmap)

In chapter 9 we asked whether a product was in stock. Now let the answer decide what the program does.

### Choose a path

Read this pseudocode from top to bottom. Only the first matching branch runs.

```text
if quantity equals 0
    display "Sold out"
else if quantity is less than 3
    display "Low stock"
else
    display "In stock"
```

Predict the messages for 0, 2 and 5. Why does 0 give just one message even though it is also less than 3?

### Repeat a task

A **for** loop visits each item in a collection. Try this in Bash. The tests `-eq` and `-lt` mean equal to and less than. Bash writes “else if” as `elif` and closes the decision with `fi`.

```bash
for quantity in 0 2 5
do
    if [ "$quantity" -eq 0 ]; then
        echo "Sold out"
    elif [ "$quantity" -lt 3 ]; then
        echo "Low stock"
    else
        echo "In stock"
    fi
done
```

Try adding 3 to the list. Which branch runs at the boundary?

A **while** loop checks its condition before each pass. Here `-gt` means greater than. Subtracting one brings the loop closer to stopping.

```bash
quantity=3
while [ "$quantity" -gt 0 ]
do
    echo "$quantity left"
    quantity=$((quantity - 1))
done
```

Start at zero and the loop prints nothing. A **do while** loop checks at the end, so the body always runs at least once. Here is a use for that in pseudocode.

```text
do
    ask for a quantity
while the quantity is negative
```

<a id="b2f-3"></a>

## 12. Simulate the server side with shell scripts [B2F - 3]

[Course map](#architecture) · [Roadmap](#roadmap)

How can a browser read our catalogue without logging into PostgreSQL? Start by making a snapshot. A shell script will ask PostgreSQL for the products and write the answer to a file.

In a terminal, create a fresh lab directory and a folder for the files the browser can request. Keep the script outside that folder.

```sh
mkdir -p catalogue/public
cd catalogue
```

For the next examples, copy each block including the first and last lines. The shell saves everything between them in the named file. The final `EOF` must be on its own line. This replaces any file with that name.

```sh
cat > export.sh <<'EOF'
#!/bin/sh
set -eu
products=$(psql -XAt -v ON_ERROR_STOP=1 -d webdevelopment -c "
    SELECT COALESCE(json_agg(p ORDER BY p.id), '[]'::json)
    FROM (SELECT id, name, quantity FROM product) AS p;
")
printf '%s\n' "$products" > public/products.json
EOF
```

The inner SELECT picks the columns. PostgreSQL gives each row the short name `p`. The function `json_agg` collects those rows into a JSON list in ID order. If there are no rows, `COALESCE` supplies an empty list.

The psql options `-XAt` skip personal settings and remove table formatting and headings. The script stops on a query error before replacing the snapshot.

Run the script and inspect its output.

```sh
sh export.sh
cat public/products.json
```

JSON is a text format for exchanging data. Square brackets hold a list and braces group the fields of each product. Your spacing may differ.

```json
[{"id":1,"name":"iMac","quantity":2},{"id":2,"name":"Keyboard","quantity":5}]
```

If you skipped PostgreSQL, save the [sample snapshot](examples/catalogue/public/products.json) as `public/products.json` and continue.

Start the server from the catalogue directory. The `--directory` option selects the public folder.

```sh
python3 -m http.server 8080 --bind 127.0.0.1 --directory public
```

Open [the product list](http://127.0.0.1:8080/products.json). Leave the server running. Each request reads the saved file. Changes in PostgreSQL only appear after you run the export again.

<a id="f2b-5"></a>

## 13. AJAX requests with plain JavaScript [F2B - 5]

[Course map](#architecture) · [Roadmap](#roadmap)

Can we change part of a page without reloading it? This technique is called AJAX (Asynchronous JavaScript and XML). We will use JSON for the data.

In a second terminal, enter the same `catalogue` directory. Run `ls public` and check for `products.json`.

### Give the page a button

The HTML below gives the button, status message and empty list an ID each. The script comes last so the elements exist when JavaScript starts.

```sh
cat > public/index.html <<'EOF'
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<title>Catalogue</title>
<h1>Products</h1>
<button id="load">Load products</button>
<p id="status" role="status"></p>
<ul id="products"></ul>
<script src="products.js"></script>
</html>
EOF
```

### Ask for products on demand

The three selectors find the elements by ID. A click calls `loadProducts`. Inside this function, `await` lets the browser do other work while it waits for the response. A loop creates one list item per product.

```sh
cat > public/products.js <<'EOF'
const list = document.querySelector('#products');
const message = document.querySelector('#status');
const button = document.querySelector('#load');

async function loadProducts() {
    button.disabled = true;
    message.textContent = 'Loading…';
    list.replaceChildren();
    try {
        const response = await fetch('products.json', { cache: 'no-store' });
        if (!response.ok) throw new Error(response.status);
        const products = await response.json();
        for (const product of products) {
            const item = document.createElement('li');
            item.textContent = product.name + ' (' + product.quantity + ')';
            list.append(item);
        }
        message.textContent = 'Products: ' + products.length;
    } catch (error) {
        message.textContent = 'Could not load products. Check products.json.';
        console.error(error);
    } finally {
        button.disabled = false;
    }
}

button.addEventListener('click', loadProducts);
EOF
```

Open [the catalogue](http://127.0.0.1:8080/) and watch the server terminal. Click **Load products**. Look for `GET /products.json` and check that the page shows iMac (2) and Keyboard (5).

Click again. The browser asks for the data again. The list still has two items because `replaceChildren()` clears it first.

**Try a missing file.** In the second terminal, rename the snapshot with `mv`.

```sh
mv public/products.json public/saved.json
```

Click again. Compare the message on the page with the 404 in the server terminal. The code checks `response.ok` and sends the failure to `catch`. The `finally` block enables the button after either outcome.

Restore the file and click again without refreshing the page.

```sh
mv public/saved.json public/products.json
```

<a id="pl-5"></a>

## 14. Scope [PL - 5]

[Course map](#architecture) · [Roadmap](#roadmap)

Scope determines where a name can be used. In our [catalogue script](examples/catalogue/public/products.js), `list` is declared outside the function. The function can use it every time you click. The name `item` exists only inside the loop body.

Open the catalogue in your browser. Open Developer Tools with F12 and choose **Console**. Type the following JavaScript there, one line at a time.

```js
const shopName = 'Webdev Shop';
function label(name) {
    const prefix = shopName + ' / ';
    return prefix + name;
}
label('Keyboard')
```

Expect `Webdev Shop / Keyboard`. The function can read the global name `shopName`. Its parameter `name` and its variable `prefix` are local to the function.

Now enter `prefix` by itself. A `ReferenceError` is the expected result. The console is outside the function.

### What about an object method?

A method is a function attached to an object. Type this example in the same console.

```js
const keyboard = {
    quantity: 5,
    available() {
        const minimum = 1;
        return this.quantity >= minimum;
    }
};
keyboard.available()
```

The result is `true`. In this call, `this` refers to `keyboard`. You can read `keyboard.quantity` from outside the method. The method keeps `minimum` local.

**Try it.** Enter `keyboard.quantity = 0` and call `keyboard.available()` again. Did the page change? This object lives in the console. It has no connection to the saved catalogue.

Stop the server with Ctrl+C in the first terminal when you finish.

<a id="angular"></a>

## 15. Angular [F2B - 6]

[Course map](#architecture) · [Roadmap](#roadmap)

In chapter 13 we created each list item ourselves. A **component** combines a template describing the page with code supplying its data. We will build the same component twice, first in Angular and then in Vue.

Start in the `catalogue` directory from chapter 12. Check that `ls public/products.json` finds the snapshot. For both chapters use a current [Node.js 24 LTS](https://nodejs.org/) release with npm. Check the installed versions with `node -v` and `npm -v`.

### Create a component

Use npx to run the Angular 21 project generator. Accept the package installation prompt. The options create a small browser app with the component and template in one file.

```sh
npx @angular/cli@21 new angular-shop --defaults --standalone --minimal --skip-git --ssr=false --routing=false
cd angular-shop
cp ../public/products.json public/products.json
```

The copy gives this app its own snapshot. Angular serves files from `public` at the root of the site.

Replace the generated entry point in this practice app. The selector tells Angular where to display the component in the generated HTML.

```sh
cat > src/main.ts <<'EOF'
import { Component } from '@angular/core';
import { bootstrapApplication } from '@angular/platform-browser';

@Component({ selector: 'app-root', template: '<h1>Products</h1>' })
class Shop {}

bootstrapApplication(Shop);
EOF
npm start -- --host 127.0.0.1 --port 4200
```

Open [the Angular shop](http://127.0.0.1:4200). When the heading appears, stop the server with Ctrl+C.

### Add an HTTP service

Angular uses TypeScript, which lets us describe the fields we expect on each product. The service requests the data. The component stores the result in a **signal**, a value Angular watches for changes.

```sh
cat > src/main.ts <<'EOF'
import { Component, Injectable, inject, signal } from '@angular/core';
import { HttpClient, provideHttpClient } from '@angular/common/http';
import { bootstrapApplication } from '@angular/platform-browser';

type Product = { id: number; name: string; quantity: number };

@Injectable({ providedIn: 'root' })
class ProductService {
  http = inject(HttpClient);
  load() {
    return this.http.get<Product[]>('/products.json');
  }
}

@Component({
  selector: 'app-root',
  template: `
    <h1>Products</h1>
    <button (click)="load()">Load products</button>
    <p>{{ error() }}</p>
    <ul>
      @for (product of products(); track product.id) {
        <li>{{ product.name }} ({{ product.quantity }})</li>
      }
    </ul>`
})
class Shop {
  service = inject(ProductService);
  products = signal<Product[]>([]);
  error = signal('');
  load() {
    this.service.load().subscribe({
      next: rows => { this.products.set(rows); this.error.set(''); },
      error: () => this.error.set('Could not load products.')
    });
  }
}

bootstrapApplication(Shop, { providers: [provideHttpClient()] });
EOF
npm start -- --host 127.0.0.1 --port 4200
```

Click **Load products**. Find the two names from chapter 10. The loop uses each product ID to recognise the same row on later requests.

Stop the server with Ctrl+C and run `cd ..` to return to `catalogue`.

<a id="vue"></a>

## 16. Vue [F2B - 6]

[Course map](#architecture) · [Roadmap](#roadmap)

Start in `catalogue`. Use the Vue project generator and choose JavaScript with no optional features or example code. If asked about a package manager, choose npm. Skip automatic installation if offered.

```sh
npm create vue@latest vue-shop
cd vue-shop
npm install
mkdir -p public
cp ../public/products.json public/products.json
```

### Create a component

Vue keeps a component in a file ending in `.vue`. Start with just the template.

```sh
cat > src/App.vue <<'EOF'
<template>
  <h1>Products</h1>
</template>
EOF
npm run dev -- --host 127.0.0.1 --port 5173 --strictPort
```

Open [the Vue shop](http://127.0.0.1:5173). Check the heading and stop the server with Ctrl+C.

### Add an HTTP service

Use the browser's fetch function from chapter 13. Put the request in its own file so the component can call it by name.

```sh
cat > src/products.js <<'EOF'
export async function loadProducts() {
  const response = await fetch('/products.json');
  if (!response.ok) throw new Error(response.status);
  return response.json();
}
EOF
```

A Vue `ref` holds a value that the template follows. Inside JavaScript we change its `.value`. Inside the template Vue reads the value for us.

```sh
cat > src/App.vue <<'EOF'
<script setup>
import { ref } from 'vue'
import { loadProducts } from './products.js'

const products = ref([])
const error = ref('')

async function load() {
  try {
    products.value = await loadProducts()
    error.value = ''
  } catch {
    error.value = 'Could not load products.'
  }
}
</script>

<template>
  <h1>Products</h1>
  <button @click="load">Load products</button>
  <p>{{ error }}</p>
  <ul>
    <li v-for="product in products" :key="product.id">
      {{ product.name }} ({{ product.quantity }})
    </li>
  </ul>
</template>
EOF
npm run dev -- --host 127.0.0.1 --port 5173 --strictPort
```

Click **Load products**. Compare the two implementations.

| Task | Angular | Vue |
| --- | --- | --- |
| Listen for a click | `(click)` | `@click` |
| Hold the list | `signal` | `ref` |
| Repeat a list item | `@for` | `v-for` |
| Identify a row | `track product.id` | `:key="product.id"` |

Both clients expect the same three fields. Can we change where the data comes from without changing either template?

Stop the server and run `cd ..` to return to `catalogue`.

<a id="b2f-4"></a>

## 17. A single-file API in plain Python [B2F - 4]

[Course map](#architecture) · [Roadmap](#roadmap)

In chapter 12 the server returned a file. Now it will run Python for each GET request. We will keep the file as input and add a question the client can ask. Which products have at least three units left?

Start in `catalogue`. Check that `cat public/products.json` shows the two products. Create a local practice server using Python's standard library.

```sh
cat > api.py <<'EOF'
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

class Catalogue(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path != "/product/":
            self.send_error(404)
            return

        query = parse_qs(url.query)
        try:
            minimum = int(query.get("minimum", ["0"])[0])
        except ValueError:
            self.send_error(400, "Use a whole number")
            return

        products = json.loads(Path("public/products.json").read_text())
        rows = [p for p in products if p["quantity"] >= minimum]
        body = json.dumps(rows).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

HTTPServer(("127.0.0.1", 8000), Catalogue).serve_forever()
EOF
python3 api.py
```

The terminal waits quietly for requests. In a second terminal, ask for all products, then add a query parameter after the question mark.

```sh
curl -i http://127.0.0.1:8000/product/
curl -i 'http://127.0.0.1:8000/product/?minimum=3'
```

With the original stock levels, only Keyboard qualifies. Find the comparison in the Python code. The loop checks each product and keeps the ones that pass.

**Try it.** Replace 3 with 6, then with `three`. Compare an empty list with status 200 to an invalid request with status 400. A valid question can have no matching results.

Stop the server with Ctrl+C. Django will use the same port and the same list address. The minimum filter belongs to this Python exercise.

<a id="django"></a>

## 18. Django

[Course map](#architecture) · [Roadmap](#roadmap)

Let's change stock levels without editing a JSON file. Django will store the products in SQLite and provide an administration page. Django REST framework (DRF) will serve the product list.

### Create a project and an app

Start in `catalogue`. Use Python 3.12 or 3.13 for this exercise. Check with `python3 --version`. Create a separate directory and a virtual environment so the packages stay inside the project.

```sh
mkdir backend
cd backend
python3 -m venv .venv
. .venv/bin/activate
python -m pip install 'Django>=5.2,<5.3' djangorestframework django-cors-headers
```

If Debian or Ubuntu reports that venv is unavailable, install `python3-venv` and repeat the environment setup. When returning in a new terminal, enter `catalogue/backend` and activate the environment again.

The project holds the settings. An app handles one part of the project, in this case the shop. The final dot creates the project in the current directory.

```sh
python -m django startproject config .
python manage.py startapp shop
```

Register the app and DRF by appending to the generated settings. The double arrow appends to a file. Run this block once.

```sh
cat >> config/settings.py <<'EOF'

INSTALLED_APPS += ["rest_framework", "shop"]
EOF
```

<a id="b2f-5"></a>

### Models, views and serializers [B2F - 5]

A **model** describes stored data. Django supplies an ID for each product. The string method gives the product a readable name in the admin page.

```sh
cat > shop/models.py <<'EOF'
from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=64)
    quantity = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name
EOF
```

A **serializer** selects the fields the client receives. Compare these names with the three fields in the Angular product type.

```sh
cat > shop/serializers.py <<'EOF'
from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "name", "quantity"]
EOF
```

A **view** handles the request. This read-only view retrieves products in ID order and uses the serializer for each row.

```sh
cat > shop/views.py <<'EOF'
from rest_framework.generics import ListAPIView
from .models import Product
from .serializers import ProductSerializer

class ProductList(ListAPIView):
    queryset = Product.objects.order_by("id")
    serializer_class = ProductSerializer
EOF
```

Connect the view to the same address we used in chapter 17. Keep the route for the administration page.

```sh
cat > config/urls.py <<'EOF'
from django.contrib import admin
from django.urls import path
from shop.views import ProductList

urlpatterns = [
    path("admin/", admin.site.urls),
    path("product/", ProductList.as_view()),
]
EOF
```

### Create the SQLite tables

A migration records a database change. The first command prepares it. The second applies it, including Django's own tables.

```sh
python manage.py makemigrations shop
python manage.py migrate
ls db.sqlite3
```

This new database starts empty. The PostgreSQL table from chapter 10 stays separate.

<a id="b2f-6"></a>

### Django admin [B2F - 6]

Register the product model so it appears in the admin page.

```sh
cat > shop/admin.py <<'EOF'
from django.contrib import admin
from .models import Product

admin.site.register(Product)
EOF
```

Create a local administrator. Choose your own username and password. Then start the development server.

```sh
python manage.py createsuperuser
python manage.py runserver 127.0.0.1:8000
```

Use a second terminal to inspect the empty list.

```sh
curl -H 'Accept: application/json' http://127.0.0.1:8000/product/
```

Expect `[]`. Open [Django admin](http://127.0.0.1:8000/admin/), sign in and choose **Products → Add product**. Save iMac with quantity 2, then Keyboard with quantity 5. Repeat the curl command. Where did the two IDs come from?

### Meet in the middle

![Saving stock in admin and requesting the changed quantity from Django](diagrams/live.svg)

The browser treats different ports as different origins. Angular uses 4200, Vue uses 5173 and Django uses 8000. Cross-Origin Resource Sharing (CORS) lets the server tell a browser which other origins may read its responses.

Stop Django with Ctrl+C. In `backend`, append these settings once. The middleware adds the response headers for our two local clients.

```sh
cat >> config/settings.py <<'EOF'

INSTALLED_APPS += ["corsheaders"]
MIDDLEWARE.insert(0, "corsheaders.middleware.CorsMiddleware")
CORS_ALLOWED_ORIGINS = [
    "http://127.0.0.1:4200",
    "http://127.0.0.1:5173",
]
EOF
python manage.py check
python manage.py runserver 127.0.0.1:8000
```

Leave Django running. In another terminal, enter `catalogue`. On GNU/Linux, use sed to replace the snapshot address in both clients. The `.bak` suffix keeps a copy of each original file. Run this replacement once.

```sh
sed -i.bak 's|/products.json|http://127.0.0.1:8000/product/|g' angular-shop/src/main.ts vue-shop/src/products.js
```

Start either client from `catalogue`. The parentheses keep the directory change inside the command. To run both, use separate terminals.

```sh
(cd angular-shop && npm start -- --host 127.0.0.1 --port 4200)
```

```sh
(cd vue-shop && npm run dev -- --host 127.0.0.1 --port 5173 --strictPort)
```

Open [Angular](http://127.0.0.1:4200) or [Vue](http://127.0.0.1:5173) using these exact addresses. Click **Load products**. In the admin page, change the Keyboard quantity from 5 to 4 and save. Click **Load products** again.

If you see **Keyboard (4)**, you have followed a change all the way from a database row to a browser. Find the corresponding GET request in Django's terminal. The snapshot still says 5.

Stop each server with Ctrl+C. In the backend terminal run `deactivate` to leave the virtual environment. Keep the generated settings, local database and credentials on your machine.

<a id="pl-6"></a>

## 19. Introduction to binary [PL - 6]

[Course map](#architecture) · [Roadmap](#roadmap)

What changed when we sold one keyboard? We saw the quantity go from 5 to 4. Let's write those numbers using only two digits, 0 and 1.

Each binary digit is a **bit**. Starting on the right, each position is worth twice as much as the previous one. Add the values of the positions that contain a 1.

| Quantity | 8 | 4 | 2 | 1 | Binary |
| --- | --- | --- | --- | --- | --- |
| 5 | 0 | 1 | 0 | 1 | 0101 |
| 4 | 0 | 1 | 0 | 0 | 0100 |
| 3 | 0 | 0 | 1 | 1 | 0011 |

For 5 we add 4 and 1. Predict the pattern for 6, then check it in the terminal. The Python format `04b` displays at least four binary digits, padding with zeros on the left.

```sh
python3 -c 'print(format(6, "04b"))'
```

Try 15 and 16. Why does 16 need another position?

Four bits give 16 patterns, from 0000 to 1111. Counting from zero makes 15 the largest unsigned value we can represent with four bits.

### From bits to the browser

Eight bits make one **byte**. A byte has 256 possible patterns. A familiar example is an RGB colour, where each of the red, green and blue channels can use one byte.

Open a page and enter this JavaScript in the browser console.

```js
document.body.style.backgroundColor = 'rgb(255, 0, 0)'
```

Change the second value to 255. Red and green light together produce yellow. Refresh to undo the change.

### One last experiment

The number 5 and the text character `5` have different representations. Compare them in the shell. The function `ord` gives the character's numeric code.

```sh
python3 -c 'print(format(5, "08b")); print(format(ord("5"), "08b"))'
```

You should see `00000101` and `00110101`. The second pattern is the byte for the character `5` in UTF-8.

Think back to the product response. JSON travels as text. When the browser parses `{"quantity":5}`, it turns the digit into a number that JavaScript can compare and use in arithmetic. Try the same operation with a quoted value in the console.

```js
JSON.parse('{"quantity":5}').quantity + 1
JSON.parse('{"quantity":"5"}').quantity + 1
```

The first expression gives 6. The second joins two pieces of text and gives `"51"`. That small difference takes us back to [variables and types](#pl-2).

## Glossary

| Term | In this course |
| --- | --- |
| [API](#b2f-4) | An application programming interface defines what a client can request and what the server returns. |
| [Boolean](#pl-2) | A value that is either true or false. |
| [Client](#http) | A program such as curl or a browser that sends requests. |
| [Component](#angular) | A piece of a user interface with its own template and behaviour. |
| [Database](#rdbms) | An organised collection of data, such as the products in our shop. |
| [DNS](#f2b-1) | The Domain Name System lets us look up records for a name, including IP addresses. |
| [Function](#pl-5) | A reusable group of instructions that can accept input and return a result. |
| [HTTP](#http) | The rules clients and servers use to exchange requests and responses. |
| [JSON](#b2f-3) | A text format for exchanging values, including lists and objects. |
| [Loop](#pl-4) | Instructions that repeat for each item or while a condition holds. |
| [Method](#pl-5) | A function attached to an object. In HTTP, a method names an action such as GET. |
| [Port](#http) | A number that helps a client reach a service on a host. |
| [Scope](#pl-5) | The part of a program where a particular name is available. |
| [Server](#requests) | A program that listens for requests and sends responses. |
| [Shell](#intro) | The program interpreting the commands you type. |
| [SQL](#b2f-2) | Structured Query Language, used to define tables and work with their rows. |
| [Terminal](#intro) | The text interface where you interact with the shell. |
| [Variable](#pl-2) | A name you use to refer to a value. |

## License

[GNU General Public License v3](LICENSE)
