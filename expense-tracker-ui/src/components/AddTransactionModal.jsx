import { useState, useEffect } from "react";
import api from "../services/api";

function AddTransactionModal({
  isOpen,
  onClose,
  onTransactionAdded,
  transaction,
}){
  const [amount, setAmount] = useState("");
  const [type, setType] = useState("expense");
  const [category, setCategory] = useState("");
  const [description, setDescription] = useState("");
  useEffect(() => {
  if (transaction) {
    setAmount(transaction.amount);
    setType(transaction.type);
    setCategory(transaction.category);
    setDescription(transaction.description);
  }
}, [transaction]);

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      if (transaction) {
  await api.put(
    `/transactions/${transaction.id}`,
    {
      amount: Number(amount),
      type,
      category,
      description,
      transaction_date:
        transaction.transaction_date,
    }
  );
} else {
  await api.post("/transactions/", {
    amount: Number(amount),
    type,
    category,
    description,
    transaction_date: new Date()
      .toISOString()
      .split("T")[0],
  });
}

      onTransactionAdded();
      onClose();
    } catch (error) {
      console.error(error);
      alert("Failed to add transaction");
    }
  };

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 bg-black/50 flex justify-center items-center">

      <div className="bg-white rounded-3xl p-8 w-[450px]">

        <h2 className="text-2xl font-bold mb-6">
  {transaction
    ? "Edit Transaction"
    : "Add Transaction"}
</h2>
        <form
          onSubmit={handleSubmit}
          className="space-y-4"
        >
          <input
            type="number"
            placeholder="Amount"
            className="w-full border p-3 rounded-xl"
            value={amount}
            onChange={(e) =>
              setAmount(e.target.value)
            }
          />

          <select
            className="w-full border p-3 rounded-xl"
            value={type}
            onChange={(e) =>
              setType(e.target.value)
            }
          >
            <option value="income">
              Income
            </option>

            <option value="expense">
              Expense
            </option>
          </select>

          <input
            type="text"
            placeholder="Category"
            className="w-full border p-3 rounded-xl"
            value={category}
            onChange={(e) =>
              setCategory(e.target.value)
            }
          />

          <input
            type="text"
            placeholder="Description"
            className="w-full border p-3 rounded-xl"
            value={description}
            onChange={(e) =>
              setDescription(e.target.value)
            }
          />

          <div className="flex gap-3">
            <button
              type="submit"
              className="bg-blue-600 text-white px-5 py-3 rounded-xl flex-1"
            >
            {transaction ? "Update" : "Save"}

            </button>

            <button
              type="button"
              onClick={onClose}
              className="bg-slate-200 px-5 py-3 rounded-xl flex-1"
            >
              Cancel
            </button>
          </div>
        </form>

      </div>
    </div>
  );
}

export default AddTransactionModal;
