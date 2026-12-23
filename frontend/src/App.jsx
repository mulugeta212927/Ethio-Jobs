
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import Register from './pages/Register';
import Navbar from './components/Navbar';
import Home from './pages/Home';
import Jobs from './pages/Jobs';
import JobDetails from './pages/JobDetails';
import EmployerRegister from './pages/EmployerRegister';
import Login from './pages/Login';
import './App.css';

function App() {
    return (
        <BrowserRouter>

            <Navbar />

            <Routes>

                <Route path="/" element={<Home />} />

                <Route path="/jobs" element={<Jobs />} />

                <Route path="/jobs/:id" element={<JobDetails />} />
               <Route path="/register" element={<Register />} />
               <Route
    path="/employer-register"
    element={<EmployerRegister />}
    
/>
<Route path="/login" element={<Login />} />
            </Routes>

        </BrowserRouter>
    );
}

export default App;
