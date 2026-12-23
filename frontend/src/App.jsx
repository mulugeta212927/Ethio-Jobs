
import { BrowserRouter, Routes, Route } from 'react-router-dom';

import Navbar from './components/Navbar';
import Home from './pages/Home';
import Jobs from './pages/Jobs';
import JobDetails from './pages/JobDetails';

import './App.css';

function App() {
    return (
        <BrowserRouter>

            <Navbar />

            <Routes>

                <Route path="/" element={<Home />} />

                <Route path="/jobs" element={<Jobs />} />

                <Route path="/jobs/:id" element={<JobDetails />} />

            </Routes>

        </BrowserRouter>
    );
}

export default App;
