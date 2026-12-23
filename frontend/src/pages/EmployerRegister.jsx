
import { useState } from 'react';
import { Link } from 'react-router-dom';
import './EmployerRegister.css';

function EmployerRegister() {

    const [formData, setFormData] = useState({
        username: '',
        email: '',
        phone: '',
        company: '',
        password: '',
        confirmPassword: ''
    });

    const [message, setMessage] = useState('');

    // Update form data
    function handleChange(e) {
        const { name, value } = e.target;

        setFormData({
            ...formData,
            [name]: value
        });
    }

    // Handle registration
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
            'Employer registration form is ready. Django connection will be added later.'
        );
    }

    return (
        <main className="employer-register-page">

            <div className="employer-register-container">

                <h1>Employer Registration</h1>

                <p className="employer-description">
                    Create an employer account and start finding qualified candidates.
                </p>

                <form onSubmit={handleSubmit}>

                    <div className="form-group">
                        <label>Username</label>

                        <input
                            type="text"
                            name="username"
                            placeholder="Enter username"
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
                            placeholder="Enter email address"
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
                            placeholder="Enter phone number"
                            value={formData.phone}
                            onChange={handleChange}
                        />
                    </div>

                    <div className="form-group">
                        <label>Company Name</label>

                        <input
                            type="text"
                            name="company"
                            placeholder="Enter company name"
                            value={formData.company}
                            onChange={handleChange}
                            required
                        />
                    </div>

                    <div className="form-group">
                        <label>Password</label>

                        <input
                            type="password"
                            name="password"
                            placeholder="Create password"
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
                            placeholder="Confirm password"
                            value={formData.confirmPassword}
                            onChange={handleChange}
                            required
                        />
                    </div>

                    <button type="submit" className="employer-submit">
                        Create Employer Account
                    </button>

                    {message && (
                        <p className="employer-message">
                            {message}
                        </p>
                    )}

                </form>

                <p className="employer-login-text">
                    Already registered? <Link to="/login">Login</Link>
                </p>

            </div>

        </main>
    );
}

export default EmployerRegister;
