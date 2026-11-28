# Assignment 3 – Real-Time WebSockets

**Architecture · Handshake · Use Cases (Chat & Live Feeds)**

**Presented by:** Kanika Agarwal and Augustiya Pratap Singh Negi

A presentation (`Assignment3.pdf`, 17 slides) explaining how WebSockets enable fast, persistent, two-way communication, with live demonstrations using an echo server, a secure (`wss`) chat application and a live Binance BTC/USDT price feed.

## Objective

To understand how WebSockets work, how a connection is established and managed, and how they are used in real applications such as chat and live data feeds, compared with HTTP polling and Server-Sent Events (SSE).

## Contents

| Slide | Topic |
|-------|-------|
| 1 | Title |
| 2 | Roadmap |
| 3 | Why real-time? (HTTP polling vs WebSocket) |
| 4 | WebSocket at a glance |
| 5 | WebSocket architecture |
| 6 | The handshake |
| 7 | Demo: echo server in the browser DevTools |
| 8–9 | Connection lifecycle (with code and output) |
| 10–11 | Use case: real-time chat, with a live demo over `wss` |
| 12 | Diagram: client–server full-duplex connection |
| 13–14 | Use case: live data feeds, with a Binance live demo |
| 15 | WebSockets vs Polling vs SSE |
| 16 | Why WebSockets, challenges and conclusion |
| 17 | Thank you and references |

---

## 1. Why Real-Time?

With **traditional HTTP polling**, the client repeatedly asks "Is there data?" and often gets "No". With **WebSockets**, the client and server open one connection and either side can send data at any time.

| Feature | HTTP Polling | WebSocket |
|---------|--------------|-----------|
| Connection | Repeated requests | Persistent |
| Communication | Request–response | Two-way |
| Server push | No direct push | Yes |
| Latency | Higher | Lower |
| Overhead | Repeated HTTP headers | Small frame header |

## 2. WebSocket at a Glance

| Item | Details |
|------|---------|
| Standard | **RFC 6455**, standardized by the IETF in 2011 |
| URL schemes | `ws://` (unencrypted) and `wss://` (encrypted with TLS) |
| Full-duplex | Client and server can send and receive at the same time |
| Persistent | One connection stays open until either side closes it |

**Key characteristics**

| Characteristic | Explanation |
|----------------|-------------|
| Low latency | Fast message exchange |
| Lightweight | Small frame headers (2–14 bytes) |
| Bidirectional | Both sides can start communication |
| Frame-based | Data is sent in WebSocket frames |

## 3. Architecture

```
Clients  <->  Load Balancer  <->  WS Servers  <->  Pub/Sub Broker  <->  Database
(browser/     (NGINX, TLS/wss)   (Node, Socket.IO,  (Redis, Kafka      (history
 mobile app)                      ws)                fan-out)           and state)
```

| Component | Role |
|-----------|------|
| Clients | Browser or mobile app |
| Load balancer | NGINX; terminates TLS (`wss`) and distributes connections |
| WebSocket servers | Node.js, Socket.IO or `ws` handle the open connections |
| Pub/Sub broker | Redis or Kafka fan-out between servers |
| Database | Stores history and state |

**Example – chat across two servers:**
`Alice → Server 1 → Redis → Server 2 → Bob`

**Why is Redis needed?** Each server only knows about its own connected clients. A pub/sub broker such as Redis lets clients connected to *different* WebSocket servers communicate.

## 4. The Handshake

A WebSocket connection starts as an ordinary HTTP request and is **upgraded**.

| Step | What happens |
|------|--------------|
| 1. Client initiates | The browser sends an HTTP `GET` request with an `Upgrade` header |
| 2. Server validates | It checks the WebSocket handshake headers and protocol version |
| 3. Server responds | `HTTP/1.1 101 Switching Protocols` confirms the upgrade |
| 4. Full-duplex | Both sides exchange messages independently over the same connection |

**Seen in the DevTools Network tab** (echo server and Binance):

| Field | Value |
|-------|-------|
| Request URL | `wss://echo.websocket.org/.ws` |
| Request method | `GET` |
| Status code | **101 Switching Protocols** |
| `Connection` | `Upgrade` |
| `Upgrade` | `websocket` |
| `Sec-Websocket-Accept` | Server's confirmation of the client's key |

---

## 5. Demo 1 – Echo Server

**Testing platform:** `https://echo.websocket.org/.ws`

Pasted into the browser console:

```js
const socket = new WebSocket("wss://echo.websocket.org/.ws");

socket.onopen = () => {
    console.log("Connected to server");
    socket.send("Hello from Kanika!");
};

socket.onmessage = (event) => {
    console.log("Server response:", event.data);
};

socket.onclose = () => {
    console.log("Connection closed");
};
```

**Result**

- Console: `Connected to server`, then two responses: `Request served by 4d896d95b55478` (a greeting the server sends on connect) and an echo of `Hello from Kanika!`.
- Network → Messages: one **sent** frame (18 B) and two **received** frames (32 B and 18 B).

## 6. Connection Lifecycle

| # | Stage | Event handler | Meaning |
|---|-------|---------------|---------|
| 1 | Open | `onopen` | Connection established |
| 2 | Message | `onmessage` | Real-time data exchange |
| 3 | Ping / Pong | – | Keep-alive; connection stays active |
| 4 | Close | `onclose` | Connection terminated |

`lifecycle.js` (from the `WebSocketDemo` project):

```js
let ws = new WebSocket("wss://echo.websocket.org");

ws.onopen = function () {
    console.log("OPEN: Connected successfully!");
    ws.send("Hello WebSocket!");
};

ws.onmessage = function (event) {
    console.log("MESSAGE:", event.data);
    ws.close();
};

ws.onerror = function (error) {
    console.log("ERROR:", error);
};

ws.onclose = function (event) {
    console.log("CLOSE:", event.code);
};
```

**Console output**

```
OPEN: Connected successfully!
MESSAGE: Request served by 4d896d95b55478
CLOSE: 1005
```

- The page closes the socket as soon as the first message arrives, so only the server's greeting is received (not the echo of the sent text).
- Close code **1005** means the connection closed **without a status code** being sent. It is reported by the browser and never sent on the wire. A clean, intentional close usually shows `1000`.
- Ping/pong frames are handled automatically by browsers and are not visible in the JavaScript API.

---

## 7. Use Case – Real-Time Chat

**How it works**

1. **Alice sends a message** through her WebSocket connection.
2. **The server receives it** and broadcasts it to the connected users.
3. **Bob receives it instantly**, without refreshing the page.

**Benefits:** instant two-way communication, no polling or page refreshes, low-latency delivery, and a persistent client–server connection.

### Live demo – chat over secure WebSockets (`wss`)

A chat application built in Node.js and served over **HTTPS on port 8443**. The chat window shows "Live Chat" with "2 online – kanika, Augustya", with messages exchanged between two users in real time.

Parts of the server (`server.js`) visible in the slides:

| Part | What it does |
|------|--------------|
| `createServer` from `node:https` with `cert.pem` / `key.pem` | Serves the page over TLS, which makes the WebSocket connection `wss://` |
| `WebSocketServer` from the `ws` package | Handles WebSocket connections |
| Static file serving | Maps `/` to `index.html`, sets `Content-Type` by extension, returns **403** if the path escapes the `public` folder (path traversal protection) and **404** if the file is missing |
| `clients = new Map()` | In-memory map of each socket to its user name |
| `broadcast(obj)` | Sends a JSON message to every client whose `readyState` is `OPEN` |
| `roster()` | Returns the list of connected user names |
| `sanitize(text)` | Collapses whitespace, trims, and limits length (names to 24 and messages to 500 characters) |
| `uniqueName(requested)` | Prevents duplicate names by adding a number suffix |

**Messages seen in the Network → WS tab** (all JSON):

| Type | Direction | Purpose |
|------|-----------|---------|
| `join` | client → server | A user joins with a name |
| `welcome` | server → client | Confirms the name and sends the user list |
| `system` | server → all | "Augustya joined" notification |
| `chat` | both | A chat message with `name`, `text` and a timestamp (`ts`) |

---

## 8. Use Case – Live Data Feeds

**How it works**

1. **The server generates data**, for example stock prices, continuously.
2. **WebSocket pushes updates** to connected clients (for example every second).
3. **The client displays live updates** instantly, without refreshing.

**Real-world applications:** live stock and cryptocurrency prices, sports scores and match updates, live analytics dashboards, weather and traffic updates.

### Live demo – Binance BTC/USDT feed

```js
const ws = new WebSocket("wss://stream.binance.com:9443/ws/btcusdt@trade");
ws.onmessage = (e) => console.log("BTC price:", JSON.parse(e.data).p);
```

**What the demo showed**

- **Headers:** status **101 Switching Protocols**, `Connection: upgrade`, and `Sec-Websocket-Extensions: permessage-deflate` (messages are compressed).
- **Console:** repeated lines such as `BTC price: 60184.93000000`, one per trade.
- **Messages tab:** a continuous stream of ~135-byte JSON trade messages with fields `e` (event type: "trade"), `E` (event time), `s` (symbol: BTCUSDT), `t` (trade ID, increasing by one each time) and `p` (price).

The server pushes each trade the moment it happens; the browser never asks for it. This is something HTTP polling cannot do efficiently.

---

## 9. WebSockets vs Polling vs SSE

| Feature | Polling | SSE | WebSockets |
|---------|---------|-----|------------|
| Communication | Repeated requests | One-way | Two-way |
| Connection | Repeated HTTP requests | Persistent | Persistent |
| Data flow | Client → Server | Server → Client | Client ↔ Server |
| Real-time performance | Less efficient | Good | Excellent |
| Best use case | Periodic updates | Live notifications | Chat and gaming |

## 10. Summary

**Why WebSockets?** Full-duplex communication, low-latency data exchange, a persistent connection, and efficiency for frequent updates.

**Challenges**

| Challenge | Why it matters |
|-----------|----------------|
| Connection management | Thousands of open connections must be tracked |
| Server resource usage | Each open connection uses memory and a file descriptor |
| Reconnection handling | Clients must reconnect after network drops |
| Security considerations | Use `wss`, validate the `Origin`, authenticate users and sanitize input |

**Conclusion:** WebSockets enable fast, persistent, two-way communication, making them ideal for applications that need real-time interaction.

## Key Terms

| Term | Meaning |
|------|---------|
| WebSocket | Protocol for persistent, full-duplex communication over a single connection |
| Full-duplex | Both sides can send and receive at the same time |
| Handshake | The HTTP upgrade that starts a WebSocket connection |
| `101 Switching Protocols` | HTTP status confirming the upgrade |
| `ws` / `wss` | Plain / TLS-encrypted WebSocket schemes |
| Frame | The unit of data sent over a WebSocket |
| Ping / Pong | Keep-alive control frames |
| Pub/Sub | Message pattern used to share events between servers |
| SSE | Server-Sent Events, a one-way server-to-client stream over HTTP |
| Polling | Repeatedly asking the server for new data |

## References

- MDN – WebSocket API: <https://developer.mozilla.org/en-US/docs/Web/API/WebSocket>
- Wikipedia – WebSocket: <https://en.wikipedia.org/wiki/WebSocket>
- GeeksforGeeks – What is WebSocket and how is it different from HTTP: <https://www.geeksforgeeks.org/web-tech/what-is-web-socket-and-how-it-is-different-from-the-http/>

## Notes on the Presentation

- **Template placeholder:** slide 12 still has the template text "Title of Your Section / Here Goes the Subtitle of Your Section", and slide 3 has a "Date" footer placeholder. Replace or remove these before submitting.
- **Demo code:** only parts of the chat server are visible on the slide, so the table above describes those parts rather than the complete file. Add the full `server.js` and `public/` folder to the project if you want the demo to be reproducible.
- **Binance feed:** the prices and trade IDs depend on when the demo was run and will differ each time.
- **Echo server:** `echo.websocket.org` is a public test service, so its greeting message and availability can change.