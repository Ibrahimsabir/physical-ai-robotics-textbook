import React, { useState } from 'react';

const RegistrationForm = ({ onRegister }) => {
  const [formData, setFormData] = useState({
    email: '',
    password: '',
    name: '',
    profile: {
      hardware_availability: 'none',
      programming_skill_level: 'beginner',
      gpu_ownership: 'none',
      robotics_familiarity: 'none',
      learning_pace: 'normal'
    }
  });

  const [errors, setErrors] = useState({});
  const [isLoading, setIsLoading] = useState(false);

  const handleChange = (e) => {
    const { name, value } = e.target;

    if (name.startsWith('profile.')) {
      const profileField = name.split('.')[1];
      setFormData(prev => ({
        ...prev,
        profile: {
          ...prev.profile,
          [profileField]: value
        }
      }));
    } else {
      setFormData(prev => ({
        ...prev,
        [name]: value
      }));
    }
  };

  const validateForm = () => {
    const newErrors = {};

    if (!formData.email) {
      newErrors.email = 'Email is required';
    } else if (!/\S+@\S+\.\S+/.test(formData.email)) {
      newErrors.email = 'Email is invalid';
    }

    if (!formData.password) {
      newErrors.password = 'Password is required';
    } else if (formData.password.length < 8) {
      newErrors.password = 'Password must be at least 8 characters';
    }

    if (!formData.name) {
      newErrors.name = 'Name is required';
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!validateForm()) {
      return;
    }

    setIsLoading(true);

    try {
      // In a real implementation, this would call the backend API
      const response = await fetch('/api/auth/register', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(formData),
      });

      if (response.ok) {
        const data = await response.json();
        onRegister && onRegister(data);
      } else {
        const errorData = await response.json();
        setErrors({ general: errorData.detail || 'Registration failed' });
      }
    } catch (error) {
      setErrors({ general: 'Network error. Please try again.' });
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="registration-form">
      <h2>Create Account</h2>

      {errors.general && (
        <div className="error-message">
          {errors.general}
        </div>
      )}

      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label htmlFor="name">Full Name</label>
          <input
            type="text"
            id="name"
            name="name"
            value={formData.name}
            onChange={handleChange}
            className={errors.name ? 'error' : ''}
          />
          {errors.name && <span className="error-text">{errors.name}</span>}
        </div>

        <div className="form-group">
          <label htmlFor="email">Email</label>
          <input
            type="email"
            id="email"
            name="email"
            value={formData.email}
            onChange={handleChange}
            className={errors.email ? 'error' : ''}
          />
          {errors.email && <span className="error-text">{errors.email}</span>}
        </div>

        <div className="form-group">
          <label htmlFor="password">Password</label>
          <input
            type="password"
            id="password"
            name="password"
            value={formData.password}
            onChange={handleChange}
            className={errors.password ? 'error' : ''}
          />
          {errors.password && <span className="error-text">{errors.password}</span>}
        </div>

        <div className="profile-section">
          <h3>User Profile</h3>
          <p>Please provide information to personalize your learning experience:</p>

          <div className="form-group">
            <label htmlFor="hardware_availability">Hardware Availability</label>
            <select
              id="hardware_availability"
              name="profile.hardware_availability"
              value={formData.profile.hardware_availability}
              onChange={handleChange}
            >
              <option value="none">No hardware</option>
              <option value="basic">Basic hardware (e.g., laptop)</option>
              <option value="advanced">Advanced hardware (e.g., good GPU)</option>
              <option value="professional">Professional hardware (e.g., dedicated robotics kit)</option>
            </select>
          </div>

          <div className="form-group">
            <label htmlFor="programming_skill_level">Programming Skill Level</label>
            <select
              id="programming_skill_level"
              name="profile.programming_skill_level"
              value={formData.profile.programming_skill_level}
              onChange={handleChange}
            >
              <option value="beginner">Beginner</option>
              <option value="intermediate">Intermediate</option>
              <option value="advanced">Advanced</option>
              <option value="expert">Expert</option>
            </select>
          </div>

          <div className="form-group">
            <label htmlFor="gpu_ownership">GPU Ownership</label>
            <select
              id="gpu_ownership"
              name="profile.gpu_ownership"
              value={formData.profile.gpu_ownership}
              onChange={handleChange}
            >
              <option value="none">No GPU</option>
              <option value="consumer">Consumer GPU (e.g., RTX 3060)</option>
              <option value="professional">Professional GPU (e.g., RTX A4000)</option>
              <option value="datacenter">Datacenter GPU (e.g., A100)</option>
            </select>
          </div>

          <div className="form-group">
            <label htmlFor="robotics_familiarity">Robotics Familiarity</label>
            <select
              id="robotics_familiarity"
              name="profile.robotics_familiarity"
              value={formData.profile.robotics_familiarity}
              onChange={handleChange}
            >
              <option value="none">No familiarity</option>
              <option value="basic">Basic familiarity</option>
              <option value="intermediate">Intermediate familiarity</option>
              <option value="advanced">Advanced familiarity</option>
            </select>
          </div>

          <div className="form-group">
            <label htmlFor="learning_pace">Learning Pace</label>
            <select
              id="learning_pace"
              name="profile.learning_pace"
              value={formData.profile.learning_pace}
              onChange={handleChange}
            >
              <option value="slow">Slow (detailed explanations)</option>
              <option value="normal">Normal</option>
              <option value="fast">Fast (concise content)</option>
            </select>
          </div>
        </div>

        <button type="submit" disabled={isLoading} className="submit-btn">
          {isLoading ? 'Registering...' : 'Register'}
        </button>
      </form>
    </div>
  );
};

export default RegistrationForm;