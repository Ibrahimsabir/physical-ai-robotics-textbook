import React, { useState } from 'react';

const TranslationToggle = ({ chapterId, content, onTranslate }) => {
  const [isTranslating, setIsTranslating] = useState(false);
  const [translatedContent, setTranslatedContent] = useState(null);
  const [currentContent, setCurrentContent] = useState(content);
  const [language, setLanguage] = useState('en'); // 'en' for English, 'ur' for Urdu

  const toggleTranslation = async () => {
    if (language === 'en') {
      // Switch to Urdu
      setIsTranslating(true);
      try {
        // In a real implementation, this would call the backend API
        const response = await fetch(`/api/chapters/${chapterId}/translate`, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({ target_language: 'ur' }),
        });

        if (response.ok) {
          const data = await response.json();
          setTranslatedContent(data.translated_content);
          setCurrentContent(data.translated_content);
          setLanguage('ur');
        } else {
          console.error('Translation failed:', response.statusText);
        }
      } catch (error) {
        console.error('Translation error:', error);
      } finally {
        setIsTranslating(false);
      }
    } else {
      // Switch back to English
      setCurrentContent(content);
      setLanguage('en');
    }
  };

  return (
    <div className="translation-toggle">
      <button
        className={`translate-btn ${language === 'ur' ? 'active' : ''}`}
        onClick={toggleTranslation}
        disabled={isTranslating}
      >
        {isTranslating ? 'Translating...' :
         language === 'ur' ? '🌙 ترجمہ کریں' : '🌙 Translate to Urdu'}
      </button>

      <div className="translated-content">
        {currentContent}
      </div>
    </div>
  );
};

export default TranslationToggle;