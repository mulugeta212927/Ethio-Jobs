
import { useState } from 'react';
import './Jobs.css';

const jobs = [
    {
        id: 1,
        title: 'Frontend Developer',
        company: 'EthioTech Solutions',
        location: 'Addis Ababa',
        jobType: 'Full Time',
        salary: 'Negotiable',
        deadline: '2027-01-15'
    },
    {
        id: 2,
        title: 'Backend Developer',
        company: 'Digital Ethiopia',
        location: 'Bahir Dar',
        jobType: 'Full Time',
        salary: 'Negotiable',
        deadline: '2027-01-20'
    },
    {
        id: 3,
        title: 'Junior React Developer',
        company: 'Abay Technology',
        location: 'Dessie',
        jobType: 'Internship',
        salary: 'Negotiable',
        deadline: '2027-01-25'
    }
];

function Jobs() {

    // Store search values
    const [search, setSearch] = useState('');
    const [location, setLocation] = useState('');
    const [jobType, setJobType] = useState('');

    // Filter jobs
    const filteredJobs = jobs.filter((job) => {

        const matchesSearch =
            job.title.toLowerCase().includes(search.toLowerCase()) ||
            job.company.toLowerCase().includes(search.toLowerCase());

        const matchesLocation =
            job.location.toLowerCase().includes(location.toLowerCase());

        const matchesJobType =
            jobType === '' || job.jobType === jobType;

        return matchesSearch && matchesLocation && matchesJobType;
    });

    return (
        <main className="jobs-page">

            <div className="jobs-header">
                <h1>Available Jobs</h1>
                <p>Explore career opportunities across Ethiopia.</p>
            </div>

            {/* SEARCH AND FILTER SECTION */}
            <div className="job-filters">

                <input
                    type="text"
                    placeholder="Search job title or company"
                    value={search}
                    onChange={(e) => setSearch(e.target.value)}
                />

                <input
                    type="text"
                    placeholder="Enter location"
                    value={location}
                    onChange={(e) => setLocation(e.target.value)}
                />

                <select
                    value={jobType}
                    onChange={(e) => setJobType(e.target.value)}
                >
                    <option value="">All Job Types</option>
                    <option value="Full Time">Full Time</option>
                    <option value="Internship">Internship</option>
                    <option value="Part Time">Part Time</option>
                    <option value="Contract">Contract</option>
                </select>

            </div>

            {/* JOB RESULTS */}
            <div className="jobs-list">

                {filteredJobs.length > 0 ? (

                    filteredJobs.map((job) => (
                        <div className="job-card" key={job.id}>

                            <h2>{job.title}</h2>

                            <p><strong>Company:</strong> {job.company}</p>
                            <p><strong>Location:</strong> {job.location}</p>
                            <p><strong>Job Type:</strong> {job.jobType}</p>
                            <p><strong>Salary:</strong> {job.salary}</p>
                            <p><strong>Deadline:</strong> {job.deadline}</p>

                            <button type="button">
                                View Details
                            </button>

                        </div>
                    ))

                ) : (

                    <p className="no-jobs">
                        No jobs found. Try another search.
                    </p>

                )}

            </div>

        </main>
    );
}

export default Jobs;
