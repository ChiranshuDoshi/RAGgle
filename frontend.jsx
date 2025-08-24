import { useState } from "react";

function App() {
  const [file, setFile] = useState(null);
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  const uploadPDF = async () => {
    const formData = new FormData();
    formData.append("file", file);
    await fetch("http://localhost:8000/upload_pdf", {
      method: "POST",
      body: formData,
    });
    alert("PDF uploaded!");
  };

  const askQuestion = async () => {
    const res = await fetch("http://localhost:8000/ask", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question }),
    });
    const data = await res.json();
    setAnswer(data.answer);
  };

  return (
    <div>
      <h1>📚 Local RAG Q&A</h1>

      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <button onClick={uploadPDF}>Upload PDF</button>

      <br /><br />

      <input
        type="text"
        placeholder="Ask a question..."
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
      />
      <button onClick={askQuestion}>Ask</button>

      <p><b>Answer:</b> {answer}</p>
    </div>
  );
}

export default App;
