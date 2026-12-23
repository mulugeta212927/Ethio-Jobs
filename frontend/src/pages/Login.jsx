
import { useState } from 'react';
import { Link } from 'react-router-dom';
import './Login.css';

function Login() {
    const [formData, setFormData] = useState({
        username: '',
        password: ''
    });

    const [message, setMessage] = useState('');

    function handleChange(e) {
        const { name, value } = e.target;

        setFormData({
            ...formData,
            [name]: value
        });
    }

    function handleSubmit(e) {
        e.preventDefault();

        if (!formData.username || !formData.password) {
            setMessage('Please enter your username and password.');
            return;
        }

        setMessage(
            'Login form is ready. Django connection will be added later.'
        );
    }

    return (
        <main className="login-page">
            <div className="login-container">
                <h1>Welcome Back</h1>

                <p className="login-description">
                    Login to your EthioJobs account.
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
                        <label>Password</label>

                        <input
                            type="password"
                            name="password"
                            placeholder="Enter your password"
                            value={formData.password}
                            onChange={handleChange}
                            required
                        />
                    </div>

                    <button type="submit" className="login-submit">
                        Login
                    </button>

                    {message && (
                        <p className="login-message">{message}</p>
                    )}
                </form>

                <p className="login-register-text">
                    Don't have an account?{' '}
                    <Link to="/register">Register as Job Seeker</Link>
                </p>

                <p className="login-register-text">
                    Are you an employer?{' '}
                    <Link to="/employer-register">
                        Create Employer Account
                    </Link>
                </p>
            </div>
        </main>
    );
}

export default Login;
