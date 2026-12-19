
import './Home.css';

function Home() {
    return (
        <main className="home">

            {/* HERO SECTION */}
            <section className="hero">
                <h1>
                    Find Your Dream Job in Ethiopia
                </h1>

                <p>
                    Discover exciting career opportunities
                    and take the next step in your professional journey.
                </p>

                <div className="hero-buttons">
                    <a href="/jobs" className="primary-btn">
                        Find Jobs
                    </a>

                    <a href="/register" className="secondary-btn">
                        Create Account
                    </a>
                </div>
            </section>

            {/* SEARCH SECTION */}
            <section className="search-section">
                <h2>Search for Jobs</h2>

                <div className="search-box">
                    <input
                        type="text"
                        placeholder="Job title or keyword"
                    />

                    <input
                        type="text"
                        placeholder="Location"
                    />

                    <button type="button">
                        Search Jobs
                    </button>
                </div>
            </section>

            {/* CATEGORIES SECTION */}
            <section className="categories-section">
                <h2>Popular Job Categories</h2>

                <div className="categories">
                    <div className="category-card">
                        <h3>Software Development</h3>
                        <p>Technology and programming jobs</p>
                    </div>

                    <div className="category-card">
                        <h3>Engineering</h3>
                        <p>Engineering and technical careers</p>
                    </div>

                    <div className="category-card">
                        <h3>Business</h3>
                        <p>Management and business opportunities</p>
                    </div>

                    <div className="category-card">
                        <h3>Marketing</h3>
                        <p>Marketing and communication jobs</p>
                    </div>
                </div>
            </section>

            {/* WHY CHOOSE US SECTION */}
            <section className="why-section">
                <h2>Why Choose EthioJobs?</h2>

                <p>
                    EthioJobs connects job seekers with employers
                    and makes finding employment opportunities
                    easier and more accessible.
                </p>
            </section>

        </main>
    );
}

export default Home;
