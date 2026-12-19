
import { Link } from 'react-router-dom';
import './Navbar.css';

function Navbar() {
    return (
        <nav className="navbar">

            {/* LOGO */}
            <Link to="/" className="navbar-logo">
                EthioJobs
            </Link>

            {/* NAVIGATION LINKS */}
            <div className="navbar-links">

                <Link to="/">Home</Link>

                <Link to="/jobs">Find Jobs</Link>

                <Link to="/about">About</Link>

            </div>

            {/* AUTHENTICATION BUTTONS */}
            <div className="navbar-actions">

                <Link to="/login" className="login-btn">
                    Login
                </Link>

                <Link to="/register" className="register-btn">
                    Register
                </Link>

            </div>

        </nav>
    );
}

export default Navbar;
