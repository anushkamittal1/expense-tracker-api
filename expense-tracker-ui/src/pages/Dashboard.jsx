import { useState, useEffect } from "react";
import { Wallet, TrendingUp, TrendingDown } from "lucide-react";
import api from "../services/api";
import AddTransactionModal from "../components/AddTransactionModal";
import ExpenseChart from "../components/ExpenseChart";


function Dashboard() {
  const [summary, setSummary] = useState({
    total_income: 0,
    total_expense: 0,
    net_balance: 0,
  });
 
  const [transactions, setTransactions] = useState([]);
  const [chartData, setChartData] = useState([]);
  const [showModal, setShowModal] = useState(false);
  const [editingTransaction, setEditingTransaction] = useState(null);
  const [filterType, setFilterType] = useState("all");
  const [searchKeyword, setSearchKeyword] = useState("");

  
  const fetchSummary = async () => {
    try {
      const res = await api.get("/transactions/summary/");
      setSummary(res.data);
    } catch (error) {
      console.error("Error fetching summary:", error);
    }
  };

  const fetchTransactions = async () => {
    try {
      const res = await api.get("/transactions/");
      setTransactions(res.data);
    } catch (error) {
      console.error("Error fetching transactions:", error);
    }
  };

  const fetchDailySummary = async () => {
  try {
    const res = await api.get("/transactions/daily-summary");

    const formattedData = Object.entries(res.data).map(
      ([date, values]) => ({
        date,
        income: values.income,
        expense: values.expense,
      })
    );

    console.log("NEW CHART DATA:", formattedData);

    setChartData(formattedData);
  } catch (error) {
    console.error(error);
  }
}; 

  useEffect(() => {
    fetchSummary();
    fetchTransactions();
    fetchDailySummary();
  }, []);
  const deleteTransaction = async (id) => {
  const confirmDelete = window.confirm(
    "Are you sure you want to delete this transaction?"
  );

  if (!confirmDelete) return;

  try {
    await api.delete(`/transactions/${id}`);

    fetchTransactions();
    fetchSummary();
    fetchDailySummary();

  } catch (error) {
    console.error(error);
    alert("Failed to delete transaction");
  }
};
  const handleLogout = () => {
    localStorage.removeItem("token");
    window.location.href = "/";
  };
   const filteredTransactions =
  transactions.filter((txn) => {

    const typeMatch =
      filterType === "all"
        ? true
        : txn.type === filterType;

    const searchMatch =
      txn.category
        .toLowerCase()
        .includes(
          searchKeyword.toLowerCase()
        );

    return typeMatch && searchMatch;
  });
  return (
    <div className="min-h-screen bg-slate-100">
      {/* Navbar */}
      <nav className="bg-slate-950 text-white px-6 py-4 flex justify-between items-center shadow-md">
        <h1 className="text-3xl font-bold">
          Expense Tracker
        </h1>

        <button
          onClick={handleLogout}
          className="bg-red-500 hover:bg-red-600 px-5 py-2 rounded-xl font-medium"
        >
          Logout
        </button>
      </nav>

      {/* Main Content */}
      <div className="p-6">
        <h1 className="text-5xl font-bold text-slate-800 mb-2">
          Welcome Back 👋
        </h1>

        <p className="text-slate-500 mb-10 text-xl">
          Here's your financial overview.
        </p>

        {/* Summary Cards */}
        <div className="grid md:grid-cols-3 gap-6 mb-10">

          <div className="bg-white rounded-3xl shadow-md p-7 flex justify-between items-center">
            <div>
              <h3 className="text-slate-500 text-xl mb-3">
                Total Balance
              </h3>

              <p className="text-5xl font-bold">
                ₹{summary.net_balance}
              </p>
            </div>

            <Wallet size={50} />
          </div>

          <div className="bg-green-500 text-white rounded-3xl shadow-md p-7 flex justify-between items-center">
            <div>
              <h3 className="text-xl mb-3">
                Total Income
              </h3>

              <p className="text-5xl font-bold">
                ₹{summary.total_income}
              </p>
            </div>

            <TrendingUp size={50} />
          </div>

          <div className="bg-red-500 text-white rounded-3xl shadow-md p-7 flex justify-between items-center">
            <div>
              <h3 className="text-xl mb-3">
                Total Expense
              </h3>

              <p className="text-5xl font-bold">
                ₹{summary.total_expense}
              </p>
            </div>

            <TrendingDown size={50} />
          </div>

        </div>

        {/* Chart Section */}
        <div className="bg-white rounded-3xl shadow-md p-7 mb-10">
          <h2 className="text-2xl font-bold mb-6">
            Daily Expense Trend
          </h2>

          <ExpenseChart data={chartData} />
        </div>

        <div className="flex gap-4 mb-6">

  <select
    value={filterType}
    onChange={(e) => setFilterType(e.target.value)}
    className="border rounded-xl px-4 py-2"
  >
    <option value="all">All</option>
    <option value="income">Income</option>
    <option value="expense">Expense</option>
  </select>

  <input
    type="text"
    placeholder="Search category..."
    value={searchKeyword}
    onChange={(e) =>
      setSearchKeyword(e.target.value)
    }
    className="border rounded-xl px-4 py-2 flex-1"
  />

</div>

        {/* Transactions Table */}
        <div className="bg-white rounded-3xl shadow-md p-7">
          <div className="flex justify-between items-center mb-6">
            <h2 className="text-2xl font-bold">
              Recent Transactions
            </h2>

            <button
              onClick={() => setShowModal(true)}
              className="bg-blue-600 text-white px-5 py-3 rounded-xl hover:bg-blue-700"
            >
              + Add Transaction
            </button>
          </div>

          <table className="w-full">
            <thead>
              <tr className="border-b">
  <th className="text-left py-4">Date</th>
  <th className="text-left py-4">Category</th>
  <th className="text-left py-4">Amount</th>
  <th className="text-left py-4">Type</th>
  <th className="text-left py-4">Actions</th>
</tr>
            </thead>

            <tbody>
              {transactions.length === 0 ? (
                <tr>
                  <td
                    colSpan="5"
                    className="py-6 text-center text-slate-500"
                  >
                    No Transactions Found
                  </td>
                </tr>
              ) : (
                filteredTransactions.map((txn) => ( 
                  <tr
                    key={txn.id}
                    className="border-b hover:bg-slate-50"
                  >
                    <td className="py-4">
                      {txn.transaction_date}
                    </td>

                    <td className="py-4">
                      {txn.category}
                    </td>

                    <td className="py-4 font-medium">
                      ₹{txn.amount}
                    </td>

                    <td className="py-4">
                      <span
                        className={`px-3 py-1 rounded-full text-sm font-medium ${
                          txn.type === "income"
                            ? "bg-green-100 text-green-700"
                            : "bg-red-100 text-red-700"
                        }`}
                      >
                        {txn.type}
                      </span>
                    </td>
                    <td className="py-4 flex gap-2">
  <button
    onClick={() => {
      setEditingTransaction(txn);
      setShowModal(true);
    }}
    className="bg-yellow-500 text-white px-3 py-1 rounded"
  >
    Edit
  </button>

  <button
    onClick={() => deleteTransaction(txn.id)}
    className="bg-red-500 text-white px-3 py-1 rounded"
  >
    Delete
  </button>
</td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      </div>

     <AddTransactionModal
  isOpen={showModal}
  transaction={editingTransaction}
  onClose={() => {
    setShowModal(false);
    setEditingTransaction(null);
  }}
  onTransactionAdded={() => {
    fetchTransactions();
    fetchSummary();
    fetchDailySummary();
  }}
/>
    </div>
  );
}

export default Dashboard;