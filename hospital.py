const fs = require("fs");
const https = require("https");
const express = require("express");
const helmet = require("helmet");
const bcrypt = require("bcrypt");

const app = express();
app.use(express.json());
app.use(helmet()); // Adds security headers automatically

// Dummy user DB
let users = [];

// Route: Register user (password hashing)
app.post("/register", async (req, res) => {
  const { username, password } = req.body;

  // Hash password with bcrypt
  const hashedPassword = await bcrypt.hash(password, 10);
  users.push({ username, password: hashedPassword });

  res.json({ message: "User registered securely!" });
});

// Route: Login (password verification)
app.post("/login", async (req, res) => {
  const { username, password } = req.body;
  const user = users.find((u) => u.username === username);

  if (!user) return res.status(400).json({ error: "User not found" });

  const valid = await bcrypt.compare(password, user.password);
  if (valid) {
    res.json({ message: "Login successful (secure)" });
  } else {
    res.status(401).json({ error: "Invalid password" });
  }
});

// Create self-signed certificate for HTTPS (demo purpose)
const options = {
  key: fs.readFileSync("key.pem"),
  cert: fs.readFileSync("cert.pem"),
};

https.createServer(options, app).listen(3000, () => {
  console.log("Secure server running at https://localhost:3000");
});