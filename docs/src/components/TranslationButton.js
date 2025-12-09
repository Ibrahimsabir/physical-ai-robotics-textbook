import React, { useState, useEffect } from 'react';
import BrowserOnly from '@docusaurus/BrowserOnly';

// This component provides a translation button that can be used in Docusaurus pages
const TranslationButton = ({ chapterId, content }) => {
  const [isTranslated, setIsTranslated] = useState(false);
  const [translatedContent, setTranslatedContent] = useState('');
  const [loading, setLoading] = useState(false);

  const handleTranslate = async () => {
    if (isTranslated) {
      // Switch back to original content
      setIsTranslated(false);
      return;
    }

    setLoading(true);
    try {
      // In a real implementation, this would call our backend API
      // For now, we'll simulate the translation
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
        setIsTranslated(true);
      } else {
        console.error('Translation failed');
      }
    } catch (error) {
      console.error('Translation error:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <BrowserOnly>
      {() => (
        <div className="translation-component">
          <button
            className="translation-button"
            onClick={handleTranslate}
            disabled={loading}
            title={isTranslated ? "Switch to English" : "Translate to Urdu"}
          >
            {loading ? 'Translating...' : isTranslated ? '🇬🇧 English' : '🇵🇰 Urdu'}
          </button>
          <div className="translation-content">
            {isTranslated ? translatedContent : content}
          </div>
        </div>
      )}
    </BrowserOnly>
  );
};

export default TranslationButton;