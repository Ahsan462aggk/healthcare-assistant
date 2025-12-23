"use client"
import { useState, useRef } from 'react';
import axios from 'axios';
import QuestionForm from '../OuestionForm/QuestionForm';
import AIResponse from '../RsponseAI/ResponseAI';

export default function Main() {
  const [aiResponse, setAiResponse] = useState(null);
  const [loading, setLoading] = useState(false);
  const aiResponseRef = useRef(null);

  const handleQuestionSubmit = async (question) => {
    setLoading(true);
    try {
      const response = await axios.post('https://ahsan462agk-myhealthcare-ai-assistant.hf.space/query', { messages: question });
      setAiResponse({ output: response.data.response });
      // Auto-scroll to the AI response section
      aiResponseRef.current.scrollIntoView({ behavior: 'smooth', block: 'start' });
    } catch (error) {
      console.error('Error fetching AI response:', error);
      setAiResponse({ output: 'An error occurred while fetching the AI response.' });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-cyan-50 via-blue-50 to-indigo-50 p-6 md:p-8 lg:p-12">
      <div className="mx-auto max-w-4xl">
        <div className="bg-white/50 backdrop-blur-lg rounded-2xl shadow-xl p-6 md:p-8 lg:p-10 border border-white/80">
          {/* Header Section */}
          <header className="mb-10 text-center space-y-4">
            <h1 className="text-5xl font-extrabold bg-gradient-to-r from-green-400 to-blue-600 bg-clip-text text-transparent">
              HealthGuard AI
            </h1>
            <p className="text-gray-600 text-lg font-medium">
              Your intelligent healthcare companion powered by AI
            </p>
          </header>

          {/* Question Form */}
          <section className="mb-12">
            <QuestionForm onSubmit={handleQuestionSubmit} loading={loading} />
          </section>

          {/* AI Response Section */}
          <section 
            ref={aiResponseRef} 
            className="transition-all duration-300 ease-in-out"
          >
            <AIResponse response={aiResponse} />
          </section>
        </div>

        {/* Watermark */}
        <div className="mt-8 text-center text-gray-400 text-sm">
          Secured with HIPAA-compliant encryption • Powered by Gemini AI
        </div>
      </div>
    </div>
  );
}
