
import { useState } from 'react';
import { Link } from 'react-router-dom';
import './Register.css';

function Register() {

    // Store registration information
    const [formData, setFormData] = useState({
        username: '',
        email: '',
        phone: '',
        password: '',
        confirmPassword: ''
    });

    const [message, setMessage] = useState('');

    // Update form data when user types
    function handleChange(e) {
        const { name, value } = e.target;

        setFormData({
            ...formData,
            [name]: value
        });
    }

    // Handle form submission
    function handleSubmit(e) {
        e.preventDefault();

        if (formData.password !== formData.confirmPassword) {
            setMessage('Passwords do not match.');
            return;
        }

        if (formData.password.length < 8) {
            setMessage('Password must contain at least 8 characters.');
            return;
        }

        setMessage(
            'Your registration form is ready. We will connect it to Django in a later lesson.'
        );
    }

    return (
        <main className="register-page">

            <div className="register-container">

                <h1>Create Your Account</h1>

                <p className="register-description">
                    Join EthioJobs and discover career opportunities.
                </p>

                <form onSubmit={handleSubmit}>

                    <div className="form-group">
                        <label>Username</label>

                        <input
                            type="text"
                            name="username"
                            placeholder="Enter your username"
                            value={formData.username}
                            onChange={handleChange}
                            required
                        />
                    </div>

                    <div className="form-group">
                        <label>Email Address</label>

                        <input
                            type="email"
                            name="email"
                            placeholder="Enter your email"
                            value={formData.email}
                            onChange={handleChange}
                            required
                        />
                    </div>

                    <div className="form-group">
                        <label>Phone Number</label>

                        <input
                            type="tel"
                            name="phone"
                            placeholder="Enter your phone number"
                            value={formData.phone}
                            onChange={handleChange}
                        />
                    </div>

                    <div className="form-group">
                        <label>Password</label>

                        <input
                            type="password"
                            name="password"
                            placeholder="Create a password"
                            value={formData.password}
                            onChange={handleChange}
                            required
                        />
                    </div>

                    <div className="form-group">
                        <label>Confirm Password</label>

                        <input
                            type="password"
                            name="confirmPassword"
                            placeholder="Confirm your password"
                            value={formData.confirmPassword}
                            onChange={handleChange}
                            required
                        />
                    </div>

                    <button type="submit" className="register-submit">
                        Create Account
                    </button>

                    {message && (
                        <p className="register-message">
                            {message}
                        </p>
                    )}

                </form>

                <p className="login-text">
                    Already have an account? <Link to="/login">Login</Link>
                </p>

            </div>

        </main>
    );
}

export default Register;
