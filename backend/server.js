// backend/server.js
const express = require("express");
const bodyParser = require("body-parser");
const axios = require("axios");
const mongoose = require("mongoose");
const cors = require("cors");
const Expense = require("./models/Expense");

const app = express();
app.use(bodyParser.json());
app.use(cors());

const MONGO_URI = process.env.MONGO_URI || "mongodb://127.0.0.1:27017/expenses_demo";

mongoose.connect(MONGO_URI, {
  useNewUrlParser: true,
  useUnifiedTopology: true
}).then(()=> console.log("MongoDB connected"))
  .catch(err => console.error("Mongo connect err", err));

// Endpoint: add an expense; calls ML microservice to predict category
app.post("/api/expenses", async (req, res) => {
  try {
    const { description, amount, userId, date } = req.body;
    if (!description || amount === undefined) {
      return res.status(400).json({ error: "description and amount required" });
    }
    // Call ML service
    const mlUrl = process.env.ML_URL || "http://127.0.0.1:5000/predict";
    const mlRes = await axios.post(mlUrl, { description });
    const predictedCategory = mlRes.data.category || "Unknown";

    const expense = new Expense({
      description,
      amount,
      predictedCategory,
      finalCategory: predictedCategory,
      userId: userId || "user_1",
      date: date ? new Date(date) : new Date()
    });
    await expense.save();
    res.json(expense);
  } catch (err) {
    console.error(err.message);
    res.status(500).json({ error: "server error" });
  }
});

// Get all expenses
app.get("/api/expenses", async (req, res) => {
  try {
    const items = await Expense.find().sort({ date: -1 }).limit(500);
    res.json(items);
  } catch (err) {
    res.status(500).json({ error: "server error" });
  }
});

// Update finalCategory (user correction) — also could be used to log feedback
app.patch("/api/expenses/:id/category", async (req, res) => {
  try {
    const { id } = req.params;
    const { finalCategory } = req.body;
    const expense = await Expense.findByIdAndUpdate(id, { finalCategory }, { new: true });
    if (!expense) return res.status(404).json({ error: "not found" });
    res.json(expense);
  } catch (err) {
    res.status(500).json({ error: "server error" });
  }
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => console.log(`Backend running on ${PORT}`));
