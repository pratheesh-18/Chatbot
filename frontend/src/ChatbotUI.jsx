import React, { useState, useRef, useEffect } from "react";
import { Send, Bot, User, Menu } from "lucide-react";
import axios from "axios";
import { useNavigate } from "react-router-dom";

export default function ChatbotUI() {
  const navigate = useNavigate();

  const [messages, setMessages] = useState([
    {
      id: 1,
      sender: "bot",
      text: "Hello 👋 How can I help you today?",
    },
  ]);

  const [input, setInput] = useState("");
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [loading, setLoading] = useState(false);

  // LOGIN
  const [isLoggedIn, setIsLoggedIn] = useState(false);
  useEffect(() => {
    const token = localStorage.getItem("token");

    if (token) {
      setIsLoggedIn(true);
      
    } else {
      setIsLoggedIn(false);
    }
  }, []);

  const handlelogin=()=>{
    navigate("/login")
    setMessages((prev) => [
        ...prev,
        {
          id: Date.now(),
          sender: "bot",
          text: "Login successful ✅",
        },
      ]);

  }
  const handleLogout = () => {
    localStorage.removeItem("token");

    setIsLoggedIn(false);
    setMessages((prev) => [
      ...prev,
      {
        id: Date.now(),
        sender: "bot",
        text: "Logged out successfully 👋",
      },
    ]);
  };

  const [waitingForExternal, setWaitingForExternal] = useState(false);
  const messagesEndRef = useRef(null);

  const apiUrl = "http://localhost:8000/chat";
  const dbApiUrl = "http://localhost:8000/dbChat";
  const externalApiUrl = "http://localhost:8000/externalChat";

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages]);

  const renderTextWithLinks = (text) => {
    if (!text) return null;

    const urlRegex = /(https?:\/\/[^\s]+)/g;

    const parts = text.split(urlRegex);

    return parts.map((part, i) => {
      if (part.match(urlRegex)) {
        return (
          <a
            key={i}
            href={part}
            target="_blank"
            rel="noopener noreferrer"
            className="text-blue-500 hover:underline break-all font-medium"
          >
            {part}
          </a>
        );
      }

      return (
        <span key={i}>
          {part.split("\n").map((line, j) => (
            <React.Fragment key={j}>
              {line}
              {j < part.split("\n").length - 1 && <br />}
            </React.Fragment>
          ))}
        </span>
      );
    });
  };

  const fetchData = async (message) => {
    try {
      const token = localStorage.getItem("token");
      if (waitingForExternal) {
        if (message.trim().toLowerCase() === "yes") {
          setLoading(true);

          const userMessages = messages.filter((m) => m.sender === "user");

          const originalQuestion = userMessages[userMessages.length - 1]?.text;

          const externalResponse = await axios.post(externalApiUrl, {
            question: originalQuestion,
          });

          const botReply = {
            id: Date.now(),
            sender: "bot",
            text: externalResponse.data.text,
          };

          setMessages((prev) => [...prev, botReply]);

          setWaitingForExternal(false);

          setLoading(false);

          return;
        }

        if (message.trim().toLowerCase() === "no") {
          const botReply = {
            id: Date.now(),
            sender: "bot",
            text: "Okay 👍 Ask another question.",
          };

          setMessages((prev) => [...prev, botReply]);

          setWaitingForExternal(false);

          return;
        }
      }

      setLoading(true);

      const targetUrl = isLoggedIn ? dbApiUrl : apiUrl;

      const headers = isLoggedIn
        ? {
            Authorization: `Bearer ${token}`,
          }
        : {};

      const response = await axios.post(
        targetUrl,
        {
          question: message,
        },
        {
          headers,
        },
      );

      const botText = response.data.text;

      const botReply = {
        id: Date.now(),
        sender: "bot",
        text: botText,
      };

      setMessages((prev) => [...prev, botReply]);

      if (botText?.toLowerCase().includes("external knowledge")) {
        setWaitingForExternal(true);
      } else {
        setWaitingForExternal(false);
      }

      setLoading(false);
    } catch (error) {
      console.log("API Error:", error);

      setLoading(false);

      if (isLoggedIn && error.response?.status === 401) {
        setMessages((prev) => [
          ...prev,
          {
            id: Date.now(),
            sender: "bot",
            text: "Session expired. Please login again.",
          },
        ]);

        handleLogout();
      } else {
        const botReply = {
          id: Date.now(),
          sender: "bot",
          text: "🔍 I could not find the answer in uploaded documents.\nCan I use external knowledge?",
        };

        setMessages((prev) => [...prev, botReply]);

        setWaitingForExternal(true);
      }
    }
  };

  const sendMessage = async () => {
    if (!input.trim()) return;

    const userMessage = {
      id: Date.now(),
      sender: "user",
      text: input,
    };

    setMessages((prev) => [...prev, userMessage]);

    const currentMessage = input;

    setInput("");

    await fetchData(currentMessage);
  };

  return (
    <div className="flex h-screen bg-gray-100">
      <div
        className={`fixed md:static z-20 top-0 left-0 h-full w-72 bg-white border-r shadow-lg transform transition-transform duration-300
        ${
          sidebarOpen ? "translate-x-0" : "-translate-x-full"
        } md:translate-x-0`}
      >
        <div className="p-5 border-b">
          <h1 className="text-2xl font-bold text-indigo-600">AI Chatbot</h1>
        </div>

        <div className="p-4 space-y-3">
          <button className="w-full bg-indigo-600 hover:bg-indigo-700 text-white py-3 rounded-xl transition">
            + New Chat
          </button>

          {!isLoggedIn ? (
            <div className="mt-6 p-4 bg-gray-50 rounded-xl border">
              <button
                onClick={handlelogin}
                className="w-full bg-indigo-500 hover:bg-indigo-600 text-white py-3 rounded-lg transition"
              >
                Login
              </button>
            </div>
          ) : (
            <div className="mt-6 p-4 bg-green-50 rounded-xl border border-green-200">
              <p className="text-green-700 text-sm font-semibold mb-2">
                Logged In Securely
              </p>

              <button
                onClick={handleLogout}
                className="w-full bg-red-500 hover:bg-red-600 text-white py-2 rounded-lg transition"
              >
                Logout
              </button>
            </div>
          )}

          <div className="space-y-2 mt-4">
            {["React Help", "Tailwind Guide", "AI Discussion"].map(
              (chat, index) => (
                <div
                  key={index}
                  className="p-3 rounded-lg cursor-pointer hover:bg-gray-100 transition"
                >
                  {chat}
                </div>
              ),
            )}
          </div>
        </div>
      </div>

      {sidebarOpen && (
        <div
          className="fixed inset-0 bg-black/40 z-10 md:hidden"
          onClick={() => setSidebarOpen(false)}
        />
      )}

      <div className="flex flex-col flex-1">
        <div className="flex items-center justify-between bg-white border-b px-4 py-3 shadow-sm">
          <div className="flex items-center gap-3">
            <button
              className="md:hidden"
              onClick={() => setSidebarOpen(!sidebarOpen)}
            >
              <Menu size={24} />
            </button>

            <h2 className="text-xl font-semibold">Chat Assistant</h2>
          </div>

          <div className="w-10 h-10 rounded-full bg-indigo-600 text-white flex items-center justify-center font-bold">
            AI
          </div>
        </div>

        <div className="flex-1 overflow-y-auto px-4 py-6 space-y-4">
          {messages.map((msg, index) => (
            <div
              key={msg.id}
              className={`flex items-end gap-2 ${
                msg.sender === "user" ? "justify-end" : "justify-start"
              }`}
            >
              {msg.sender === "bot" && (
                <div className="bg-indigo-600 text-white p-2 rounded-full flex-shrink-0">
                  <Bot size={18} />
                </div>
              )}

              <div
                className={`flex flex-col gap-2 max-w-[80%] md:max-w-[60%] ${msg.sender === "user" ? "items-end" : "items-start"}`}
              >
                <div
                  className={`px-4 py-3 rounded-2xl shadow-sm whitespace-pre-wrap ${
                    msg.sender === "user"
                      ? "bg-indigo-600 text-white rounded-br-sm"
                      : "bg-white text-gray-800 rounded-bl-sm"
                  }`}
                >
                  {renderTextWithLinks(msg.text)}
                </div>

                {msg.sender === "bot" &&
                  msg.text
                    ?.toLowerCase()
                    .includes("can i use external knowledge") &&
                  index === messages.length - 1 && (
                    <div className="flex gap-2">
                      <button
                        onClick={() => fetchData("yes")}
                        className="px-4 py-1.5 bg-green-500 hover:bg-green-600 text-white rounded-lg transition"
                      >
                        Yes
                      </button>

                      <button
                        onClick={() => fetchData("no")}
                        className="px-4 py-1.5 bg-red-500 hover:bg-red-600 text-white rounded-lg transition"
                      >
                        No
                      </button>
                    </div>
                  )}
              </div>

              {msg.sender === "user" && (
                <div className="bg-gray-800 text-white p-2 rounded-full flex-shrink-0">
                  <User size={18} />
                </div>
              )}
            </div>
          ))}

          {loading && (
            <div className="flex items-end gap-2 justify-start">
              <div className="bg-indigo-600 text-white p-2 rounded-full">
                <Bot size={18} />
              </div>

              <div className="bg-white px-4 py-3 rounded-2xl rounded-bl-sm shadow-sm">
                <div className="flex gap-1">
                  <span className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></span>
                  <span className="w-2 h-2 bg-gray-400 rounded-full animate-bounce [animation-delay:0.2s]"></span>
                  <span className="w-2 h-2 bg-gray-400 rounded-full animate-bounce [animation-delay:0.4s]"></span>
                </div>
              </div>
            </div>
          )}

          <div ref={messagesEndRef} />
        </div>

        {/* Input Box */}
        <div className="bg-white border-t p-4">
          <div className="flex items-center gap-3 bg-gray-100 rounded-2xl px-4 py-2">
            <input
              type="text"
              placeholder="Type your message..."
              className="flex-1 bg-transparent outline-none text-gray-700"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && sendMessage()}
            />

            <button
              onClick={sendMessage}
              className="bg-indigo-600 hover:bg-indigo-700 text-white p-3 rounded-xl transition"
            >
              <Send size={18} />
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
