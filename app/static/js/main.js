// Utility functions for fetch requests
async function fetchApi(url, options = {}) {
    try {
        const response = await fetch(url, options);
        if (!response.ok) {
            const errorData = await response.json().catch(() => ({}));
            throw new Error(errorData.error || `HTTP error! status: ${response.status}`);
        }
        return await response.json();
    } catch (error) {
        console.error("API Fetch Error:", error);
        throw error;
    }
}

// Example: Function to cast vote asynchronously
async function castVote(electionId, candidateId) {
    try {
        const result = await fetchApi('/voter/api/vote', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                election_id: electionId,
                candidate_id: candidateId
            })
        });
        
        alert('Vote cast successfully. Hash: ' + result.integrity_hash);
        // Dispatch event or reload page part
        window.location.reload();
    } catch (e) {
        alert('Error casting vote: ' + e.message);
    }
}

document.addEventListener('DOMContentLoaded', () => {
    // any DOM setup can go here
});
