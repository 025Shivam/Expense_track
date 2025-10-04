// backend/models/Expense.js
const mongoose = require("mongoose");

const ExpenseSchema = new mongoose.Schema({
  description: { type: String, required: true },
  amount: { type: Number, required: true },
  predictedCategory: { type: String },
  finalCategory: { type: String },
  userId: { type: String, default: "user_1" },
  date: { type: Date, default: Date.now },
  createdAt: { type: Date, default: Date.now }
});

module.exports = mongoose.model("Expense", ExpenseSchema);
