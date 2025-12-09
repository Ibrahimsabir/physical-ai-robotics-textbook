import React, { useState } from 'react';
import BrowserOnly from '@docusaurus/BrowserOnly';

// This component provides a personalization button that can be used in Docusaurus pages
const PersonalizationButton = ({ chapterId }) => {
  const [isPersonalized, setIsPersonalized] = useState(false);
  const [personalizedContent, setPersonalizedContent] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handlePersonalize = async () => {
    if (isPersonalized) {
      // Reset to original content
      setIsPersonalized(false);
      setPersonalizedContent('');
      setError(null);
      return;
    }

    setLoading(true);
    setError(null);

    try {
      // Get user ID from session/local storage
      // In a real implementation, this would come from authentication
      const userId = localStorage.getItem('user_id') || 'demo_user';

      const response = await fetch(`/api/chapters/${chapterId}/personalize`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ user_id: userId }),
      });

      if (response.ok) {
        const data = await response.json();
        setPersonalizedContent(data.personalized_content);
        setIsPersonalized(true);
      } else {
        const errorData = await response.json();
        setError(errorData.detail || 'Personalization failed');
      }
    } catch (err) {
      setError('Network error. Please try again.');
      console.error('Personalization error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <BrowserOnly>
      {() => (
        <div className="personalization-component">
          <button
            className="personalization-button"
            onClick={handlePersonalize}
            disabled={loading}
            title={isPersonalized ? "Reset to original" : "Personalize this chapter"}
          >
            {loading ? 'Personalizing...' : isPersonalized ? 'Reset' : '🔧 Personalize This Chapter'}
          </button>

          {error && (
            <div className="error-message">
              {error}
            </div>
          )}

          {isPersonalized && (
            <div className="personalized-content">
              {personalizedContent}
            </div>
          )}
        </div>
      )}
    </BrowserOnly>
  );
};

export default PersonalizationButton;