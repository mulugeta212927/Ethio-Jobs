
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
    return (
        <main className="jobs-page">
            <div className="jobs-header">
                <h1>Available Jobs</h1>
                <p>Explore career opportunities across Ethiopia.</p>
            </div>

            <div className="jobs-list">
                {jobs.map((job) => (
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
                ))}
            </div>
        </main>
    );
}

export default Jobs;
