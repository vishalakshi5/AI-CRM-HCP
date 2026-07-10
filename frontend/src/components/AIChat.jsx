import { useState } from "react";
import { useDispatch } from "react-redux";
import { updateInteraction } from "../store/interactionSlice";
import axios from "axios";
function AIChat() {

  const [message, setMessage] = useState("");
  const [chatLog, setChatLog] = useState([]);
  const dispatch = useDispatch();
const handleSend = async () => {
  setChatLog((prev) => [...prev, { role: "user", text: message }]);

  try {
    const response = await axios.post(
      "http://127.0.0.1:8000/chat",
      {
        message: message,
      }
    );

    console.log(response.data);
    const formState = response.data.form_state;

    setChatLog((prev) => [...prev, { role: "assistant", text: response.data.reply }]);

    dispatch(
      updateInteraction({
        hcpName: formState.doctor_name || "",
        date: formState.date || "",
        products: (formState.products || []).join(", "),
        sentiment: formState.sentiment
          ? formState.sentiment.charAt(0).toUpperCase() + formState.sentiment.slice(1).toLowerCase()
          : "",
        brochuresShared: formState.brochure_shared || false,
        notes: formState.notes || "",
        summary: response.data.reply,
      })
    );

    setMessage("");
  } catch (error) {
    console.error(error);
  }
};
  return (
    <div className="chat-container">
      <h2>AI Assistant</h2>

      <div className="chat-messages">
        <div className="ai-message">
          👋 Hi! Tell me about your interaction with the doctor.
        </div>
        {chatLog.map((msg, index) => (
          <div
            key={index}
            className={msg.role === "user" ? "user-message" : "ai-message"}
          >
            {msg.text}
          </div>
        ))}
      </div>
      <div className="chat-input-area">
        <textarea
            value={message}
            onChange={(e) => setMessage(e.target.value)}
            placeholder="Example: Today I met Dr. Smith and discussed Panadol. The sentiment was positive and I shared brochures."
        ></textarea>

        <button onClick={handleSend}>
            Send
            </button>
      </div>
    </div>
  );
}

export default AIChat;                                        