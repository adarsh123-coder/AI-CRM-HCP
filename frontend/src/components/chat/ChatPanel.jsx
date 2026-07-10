import "./ChatPanel.css";

import { useState, useRef, useEffect } from "react";
import { useDispatch, useSelector } from "react-redux";

import {
  applyFormUpdate,
  addChatMessage,
  setLoading,
} from "../../redux/interactionSlice";

import { sendChatMessage } from "../../services/api";

const SESSION_ID =
  "session-" + Math.random().toString(36).slice(2, 10);

export default function ChatPanel({ height }) {

  const dispatch = useDispatch();

  const form = useSelector(
    (state) => state.interaction.form
  );

  const chatHistory = useSelector(
    (state) => state.interaction.chatHistory
  );

  const isLoading = useSelector(
    (state) => state.interaction.isLoading
  );

  const [input, setInput] = useState("");

  const scrollRef = useRef(null);

  useEffect(() => {

    if (scrollRef.current) {

      scrollRef.current.scrollTop =
        scrollRef.current.scrollHeight;

    }

  }, [chatHistory, isLoading]);

  const handleSend = async () => {

    const message = input.trim();

    if (!message || isLoading) return;

    dispatch(
      addChatMessage({
        role: "user",
        content: message,
      })
    );

    setInput("");

    dispatch(setLoading(true));

    try {

      const data = await sendChatMessage(
        SESSION_ID,
        message,
        form
      );

      if (data.updated_form_state) {

        dispatch(
          applyFormUpdate(
            data.updated_form_state
          )
        );

      }

      dispatch(
        addChatMessage({
          role: "assistant",
          content:
            data.reply ||
            data.response ||
            "Interaction completed successfully.",
        })
      );

    } catch (err) {

      dispatch(
        addChatMessage({
          role: "assistant",
          content:
            "Unable to connect to the backend server.",
        })
      );

    } finally {

      dispatch(setLoading(false));

    }

  };

  const handleKeyDown = (e) => {

    if (
      e.key === "Enter" &&
      !e.shiftKey
    ) {

      e.preventDefault();

      handleSend();

    }

  };

  return (

    <section
      className="chat-panel"
      style={{
        height: `${height}px`,
      }}
    >

      <div className="panel-header">

        <span>
          🤖 AI Assistant
        </span>

        <span className="status-badge">
          Online
        </span>

      </div>

      <div
        className="chat-messages"
        ref={scrollRef}
      >

        {chatHistory.length === 0 && (

          <div className="empty-hint">

            <strong>
              Start a conversation with AI
            </strong>

            <br />
            <br />

            Example:

            <br />

            Today at 10:30 AM I met Dr. Rajesh Sharma.

            <br />

            We discussed CardioX.

            <br />

            The doctor showed positive interest.

            <br />

            I shared brochures and samples.

          </div>

        )}

        {chatHistory.map((msg, index) => (

          <div
            key={index}
            className={`chat-bubble ${msg.role}`}
            style={{ whiteSpace: "pre-wrap" }}
          >
            {msg.content}
          </div>
        ))}

        {isLoading && (

          <div className="chat-bubble assistant">

            🤖 Thinking...

          </div>

        )}

      </div>

      <div className="chat-input-row">

        <input

          value={input}

          placeholder="Describe today's interaction..."

          onChange={(e) =>
            setInput(e.target.value)
          }

          onKeyDown={handleKeyDown}

          disabled={isLoading}

        />

        <button

          onClick={handleSend}

          disabled={isLoading}

        >

          Send

        </button>

      </div>

    </section>

  );

}