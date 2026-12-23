
import { Link, useNavigate } from 'react-router-dom';
import { logout } from '../utils/auth';
import './Navbar.css';

function Navbar() {
    const navigate = useNavigate();

    const token = localStorage.getItem('token');
    const username = localStorage.getItem('username');

    function handleLogout() {
        logout();
        navigate('/login');
    }

    return (
        <nav className="navbar">
            <Link to="/" className="navbar-logo">
                EthioJobs
            </Link>

            <div className="navbar-links">
                <Link to="/">Home</Link>
                <Link to="/jobs">Find Jobs</Link>
                <Link to="/about">About</Link>
            </div>

            <div className="navbar-actions">
                {token ? (
                    <>
                        <span>Welcome, {username}</span>

                        <button
                            onClick={handleLogout}
                            className="logout-btn"
                        >
                            Logout
                        </button>
                    </>
                ) : (
                    <>
                        <Link to="/login" className="login-btn">
                            Login
                        </Link>

                        <Link to="/register" className="register-btn">
                            Register
                        </Link>
                    </>
                )}
            </div>
        </nav>
    );
}

export default Navbar;
