import React, { useState } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { updateInteractionData, setLoading } from '../redux/interactionSlice';
import axios from 'axios';

export default function ChatInteraction() {
  const [input, setInput] = useState('');
  const [messages, setMessages] = useState([
    { role: 'assistant', content: 'Log interaction details here (e.g., "Met Dr. Smith, discussed Product X efficacy, positive sentiment, shared brochure") or ask for help.' }
  ]);
  const dispatch = useDispatch();
  const { data } = useSelector((state) => state.interaction);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!input.trim()) return;

    const userMessage = { role: 'user', content: input };
    setMessages(prev => [...prev, userMessage]);
    setInput('');
    dispatch(setLoading(true));

    try {
      const response = await axios.post('http://localhost:8000/chat', {
        message: userMessage.content,
        interaction_state: data
      });

      const { assistant, interaction_state } = response.data;

      if (interaction_state) {
        dispatch(updateInteractionData(interaction_state));
      }

      if (assistant && assistant.message) {
        setMessages(prev => [...prev, { role: 'assistant', content: assistant.message }]);
      }

    } catch (error) {
      console.error("Error sending message:", error);
      setMessages(prev => [...prev, { role: 'assistant', content: "Sorry, I encountered an error." }]);
    } finally {
      dispatch(setLoading(false));
    }
  };

  return (
    <div className="chat-container">
      <div className="chat-header">
        <div className="chat-title">
          <span>🤖</span> AI Assistant
        </div>
        <div style={{ fontSize: '0.85rem', color: '#64748b', marginTop: '0.25rem' }}>
          Log interaction via chat
        </div>
      </div>

      <div className="chat-messages">
        {messages.map((msg, idx) => (
          <div key={idx} className={`message ${msg.role}`}>
            {msg.content}
          </div>
        ))}
      </div>

      <form className="chat-input-area" onSubmit={handleSubmit}>
        <input
          type="text"
          className="chat-input"
          placeholder="Describe interaction..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
        />
        <button type="submit" className="chat-submit">Log</button>
      </form>
    </div>
  );
}
