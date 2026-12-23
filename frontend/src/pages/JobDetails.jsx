
import { useParams, Link } from 'react-router-dom';
import jobs from '../data/jobs';
import './JobDetails.css';

function JobDetails() {

    // Get the job ID from the URL
    const { id } = useParams();

    // Find the selected job
    const job = jobs.find((item) => item.id === Number(id));

    // Display message if job does not exist
    if (!job) {
        return (
            <div className="job-not-found">
                <h2>Job Not Found</h2>
                <Link to="/jobs">Back to Jobs</Link>
            </div>
        );
    }

    return (
        <main className="job-details">

            <h1>{job.title}</h1>

            <div className="job-details-card">

                <h2>Job Information</h2>

                <p><strong>Company:</strong> {job.company}</p>

                <p><strong>Location:</strong> {job.location}</p>

                <p><strong>Job Type:</strong> {job.jobType}</p>

                <p><strong>Salary:</strong> {job.salary}</p>

                <p><strong>Application Deadline:</strong> {job.deadline}</p>

                <h2>Job Description</h2>

                <p>{job.description}</p>

                <h2>Requirements</h2>

                <p>{job.requirements}</p>

                <Link to="/jobs" className="back-btn">
                    Back to Jobs
                </Link>

            </div>

        </main>
    );
}

export default JobDetails;
