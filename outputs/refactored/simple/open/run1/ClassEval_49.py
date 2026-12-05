from typing import List, Dict, Any

class JobMarketplace:
    """
    A marketplace for managing job listings and candidate resumes, 
    providing functionality to match candidates with positions.
    """

    def __init__(self) -> None:
        self.job_listings: List[Dict[str, Any]] = []
        self.resumes: List[Dict[str, Any]] = []

    def post_job(self, job_title: str, company: str, requirements: List[str]) -> None:
        """
        Publishes a new job position.
        
        :param job_title: The title of the position.
        :param company: The company offering the position.
        :param requirements: A list of required skills/qualifications.
        :return: None
        >>> jobMarketplace = JobMarketplace()
        >>> jobMarketplace.post_job("Software Engineer", "ABC Company", ['requirement1', 'requirement2'])
        >>> jobMarketplace.job_listings
        [{'job_title': 'Software Engineer', 'company': 'ABC Company', 'requirements': ['requirement1', 'requirement2']}]
        """
        self.job_listings.append({
            'job_title': job_title,
            'company': company,
            'requirements': requirements
        })

    def remove_job(self, job: Dict[str, Any]) -> None:
        """
        Removes a job position from the listings.
        
        :param job: The job dictionary to be removed.
        :return: None
        >>> jobMarketplace = JobMarketplace()
        >>> jobMarketplace.job_listings = [{"job_title": "Software Engineer", "company": "ABC Company", "requirements": ['requirement1', 'requirement2']}]
        >>> jobMarketplace.remove_job(jobMarketplace.job_listings[0])
        >>> jobMarketplace.job_listings
        []
        """
        if job in self.job_listings:
            self.job_listings.remove(job)

    def submit_resume(self, name: str, skills: List[str], experience: str) -> None:
        """
        Submits a candidate's resume to the marketplace.
        
        :param name: The candidate's name.
        :param skills: A list of the candidate's skills.
        :param experience: A description of the candidate's experience.
        :return: None
        >>> jobMarketplace = JobMarketplace()
        >>> jobMarketplace.submit_resume("Tom", ['skill1', 'skill2'], "experience")
        >>> jobMarketplace.resumes
        [{'name': 'Tom', 'skills': ['skill1', 'skill2'], 'experience': 'experience'}]
        """
        self.resumes.append({
            'name': name,
            'skills': skills,
            'experience': experience
        })

    def withdraw_resume(self, resume: Dict[str, Any]) -> None:
        """
        Removes a candidate's resume from the marketplace.
        
        :param resume: The resume dictionary to be removed.
        :return: None
        >>> jobMarketplace = JobMarketplace()
        >>> jobMarketplace.resumes = [{"name": "Tom", "skills": ['skill1', 'skill2'], "experience": "experience"}]
        >>> jobMarketplace.withdraw_resume(jobMarketplace.resumes[0])
        >>> jobMarketplace.resumes
        []
        """
        if resume in self.resumes:
            self.resumes.remove(resume)

    def search_jobs(self, criteria: str) -> List[Dict[str, Any]]:
        """
        Searches for job positions that include the specified criteria in their requirements.
        
        :param criteria: The skill or requirement to search for.
        :return: A list of job positions matching the criteria.
        >>> jobMarketplace = JobMarketplace()
        >>> jobMarketplace.job_listings = [{"job_title": "Software Engineer", "company": "ABC Company", "requirements": ['skill1', 'skill2']}]
        >>> jobMarketplace.search_jobs("skill1")
        [{'job_title': 'Software Engineer', 'company': 'ABC Company', 'requirements': ['skill1', 'skill2']}]
        """
        return [job for job in self.job_listings if criteria in job.get('requirements', [])]

    def matches_requirements(self, resume: Dict[str, Any], job: Dict[str, Any]) -> bool:
        """
        Checks if a candidate's skills satisfy all the requirements of a job.
        
        :param resume: The candidate's resume dictionary.
        :param job: The job position dictionary.
        :return: True if all job requirements are present in the candidate's skills, False otherwise.
        """
        skills = resume.get('skills', [])
        requirements = job.get('requirements', [])
        return all(req in skills for req in requirements)

    def get_job_applicants(self, job: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Retrieves all candidates whose skills match the requirements of the given job.
        
        :param job: The job position dictionary.
        :return: A list of resumes that meet the job requirements.
        >>> jobMarketplace = JobMarketplace()
        >>> jobMarketplace.resumes = [{"name": "Tom", "skills": ['skill1', 'skill2'], "experience": "experience"}]
        >>> jobMarketplace.job_listings = [{"job_title": "Software Engineer", "company": "ABC Company", "requirements": ['skill1', 'skill2']}]
        >>> jobMarketplace.get_job_applicants(jobMarketplace.job_listings[0])
        [{'name': 'Tom', 'skills': ['skill1', 'skill2'], 'experience': 'experience'}]
        """
        return [resume for resume in self.resumes if self.matches_requirements(resume, job)]
