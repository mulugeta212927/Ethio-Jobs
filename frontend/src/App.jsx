
import { BrowserRouter, Routes, Route } from 'react-router-dom';

import Navbar from './components/Navbar';

function Home() {
    return (
        <div className="home">
            <h1>Welcome to EthioJobs</h1>

            <p>
                Find your dream job and build your future
                with exciting career opportunities in Ethiopia.
            </p>
        </div>
    );
}

function App() {
    return (
        <BrowserRouter>

            <Navbar />

            <Routes>
                <Route path="/" element={<Home />} />
            </Routes>

        </BrowserRouter>
    );
}

export default App;
