// Chapter 10 — Simple Node.js HTTP Server
const http = require('http');
const os = require('os');

const PORT = process.env.PORT || 3000;

const server = http.createServer((req, res) => {
  if (req.url === '/health') {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ status: 'ok' }));
    return;
  }

  res.writeHead(200, { 'Content-Type': 'text/html' });
  res.end(`
    <html>
    <body style="font-family:Arial;text-align:center;padding:50px">
      <h1>Chapter 10 — Dockerfile Demo</h1>
      <p>Served by Node.js inside a Docker container</p>
      <p>Hostname: <strong>${os.hostname()}</strong></p>
      <p>NODE_ENV: <strong>${process.env.NODE_ENV || 'development'}</strong></p>
    </body>
    </html>
  `);
});

server.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});
