import { useEffect, useRef } from 'react';
import { FiChevronRight } from 'react-icons/fi';

export default function AIResponse({ response }) {
  const responseRef = useRef(null);
  const responseText = response?.output || '';

  // Automatically scroll to the bottom when the response updates
  useEffect(() => {
    if (responseRef.current) {
      responseRef.current.scrollTo({
        top: responseRef.current.scrollHeight,
        behavior: 'smooth',
      });
    }
  }, [responseText]);

  return (
    <div
      className="bg-white/70 backdrop-blur-lg rounded-xl shadow-sm border border-gray-100/80 overflow-hidden"
      ref={responseRef}
    >
      <div className="p-6 md:p-8 space-y-4">
        <div className="flex items-center gap-3">
          <div className="bg-gradient-to-r from-green-400 to-blue-500 p-2 rounded-lg">
            <FiChevronRight className="text-white text-xl" />
          </div>
          <h2 className="text-2xl font-bold bg-gradient-to-r from-green-600 to-blue-600 bg-clip-text text-transparent">
            AI Analysis
          </h2>
        </div>

        <div className="space-y-6">
          {!responseText ? (
            <div className="flex items-center gap-3 text-gray-400/80">
              <div className="h-3 w-3 bg-current rounded-full animate-pulse" />
              <p className="italic">Awaiting your question...</p>
            </div>
          ) : (
            <div className="prose prose-lg max-w-none text-gray-700">
              {responseText.split('\n').map((line, index) => (
                <p key={index} className="flex gap-2">
                  {index > 0 && (
                    <span className="text-green-500/50">▹</span>
                  )}
                  {line}
                </p>
              ))}
            </div>
          )}
        </div>
      </div>

      {responseText && (
        <div className="bg-gray-50/50 border-t border-gray-100/50 px-6 py-3 text-sm text-gray-500">
          AI-generated content • Consult a healthcare professional for medical advice
        </div>
      )}
    </div>
  );
}