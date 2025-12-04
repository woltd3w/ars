// Audio Recognition Tool - JavaScript
document.addEventListener('DOMContentLoaded', function() {
    // File upload drag & drop functionality
    const dropZone = document.getElementById('fileDropZone');
    const fileInput = document.getElementById('fileInput');
    
    // Drag and drop events
    dropZone.addEventListener('dragover', function(e) {
        e.preventDefault();
        dropZone.classList.add('dragover');
    });
    
    dropZone.addEventListener('dragleave', function(e) {
        e.preventDefault();
        dropZone.classList.remove('dragover');
    });
    
    dropZone.addEventListener('drop', function(e) {
        e.preventDefault();
        dropZone.classList.remove('dragover');
        
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            handleFileUpload(files[0]);
        }
    });
    
    // File input change
    fileInput.addEventListener('change', function(e) {
        if (e.target.files.length > 0) {
            handleFileUpload(e.target.files[0]);
        }
    });
    
    // Enter key for YouTube URL
    document.getElementById('youtubeUrl').addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            analyzeYoutube();
        }
    });
});

function handleFileUpload(file) {
    // Validate file
    const allowedTypes = ['audio/mp3', 'audio/wav', 'audio/m4a', 'audio/aac', 'audio/mpeg'];
    const maxSize = 50 * 1024 * 1024; // 50MB
    
    if (!allowedTypes.includes(file.type) && !isValidExtension(file.name)) {
        showError('Nieprawidłowy format pliku. Obsługiwane: MP3, WAV, M4A, AAC');
        return;
    }
    
    if (file.size > maxSize) {
        showError('Plik jest za duży. Maksymalny rozmiar: 50MB');
        return;
    }
    
    // Show loading
    showLoading();
    
    // Create form data
    const formData = new FormData();
    formData.append('file', file);
    
    // Upload file
    uploadFile(formData, file.name);
}

function isValidExtension(filename) {
    const validExtensions = ['.mp3', '.wav', '.m4a', '.aac'];
    const extension = filename.toLowerCase().substring(filename.lastIndexOf('.'));
    return validExtensions.includes(extension);
}

function analyzeYoutube() {
    const urlInput = document.getElementById('youtubeUrl');
    const url = urlInput.value.trim();
    
    if (!url) {
        showError('Proszę podać link YouTube');
        return;
    }
    
    // Basic YouTube URL validation
    const youtubeRegex = /^(https?:\/\/)?(www\.)?(youtube\.com|youtu\.be)\/.+/;
    if (!youtubeRegex.test(url)) {
        showError('Nieprawidłowy link YouTube');
        return;
    }
    
    // Show loading
    showLoading();
    
    // Create form data
    const formData = new FormData();
    formData.append('youtube_url', url);
    
    // Upload URL
    uploadFile(formData, 'YouTube Video');
}

function uploadFile(formData, fileName) {
    fetch('/upload', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        hideLoading();
        
        if (data.error) {
            showError(data.error);
        } else {
            displayResults(data, fileName);
        }
    })
    .catch(error => {
        hideLoading();
        console.error('Błąd:', error);
        showError('Wystąpił błąd podczas przetwarzania. Spróbuj ponownie.');
    });
}

function displayResults(data, originalFileName) {
    const resultsSection = document.getElementById('resultsSection');
    const resultsContent = document.getElementById('resultsContent');
    
    resultsContent.innerHTML = '';
    
    if (!data.similarity_found || !data.matches || data.matches.length === 0) {
        // No matches found
        resultsContent.innerHTML = `
            <div class="no-matches">
                <i class="fas fa-music"></i>
                <h3>Nie znaleziono podobieństw</h3>
                <p>Audio <strong>${originalFileName}</strong> nie zostało znalezione w bazie danych AcoustID.</p>
                <p>To może oznaczać, że:</p>
                <ul style="text-align: left; display: inline-block; margin-top: 10px;">
                    <li>Ten utwór nie jest jeszcze w bazie AcoustID</li>
                    <li>Jakość nagrania jest zbyt niska</li>
                    <li>Jest to oryginalne nagranie</li>
                </ul>
            </div>
        `;
    } else {
        // Show matches
        resultsContent.innerHTML = `<h3>Znaleziono ${data.matches.length} możliwych dopasowań:</h3>`;
        
        data.matches.forEach(match => {
            const confidenceClass = getConfidenceClass(match.confidence);
            const matchCard = createMatchCard(match, confidenceClass);
            resultsContent.appendChild(matchCard);
        });
    }
    
    resultsSection.style.display = 'block';
    resultsSection.scrollIntoView({ behavior: 'smooth' });
}

function createMatchCard(match, confidenceClass) {
    const card = document.createElement('div');
    card.className = 'match-card';
    
    const minutes = Math.floor(match.duration / 60);
    const seconds = match.duration % 60;
    const duration = minutes > 0 ? `${minutes}:${seconds.toString().padStart(2, '0')}` : `${seconds}s`;
    
    const albumText = match.album ? ` • ${match.album}` : '';
    const dateText = match.release_date ? ` • ${match.release_date}` : '';
    
    card.innerHTML = `
        <div class="match-header">
            <div class="match-info">
                <h3>${escapeHtml(match.title)}</h3>
                <div class="artist">${escapeHtml(match.artist)}</div>
            </div>
            <div class="confidence ${confidenceClass}">
                ${Math.round(match.confidence)}% podobieństwa
            </div>
        </div>
        <div class="match-details">
            Czas trwania: ${duration}${albumText}${dateText}
        </div>
        <div class="match-links">
            <a href="${match.youtube_search}" target="_blank" class="youtube-link">
                <i class="fab fa-youtube"></i> Szukaj na YouTube
            </a>
            <a href="${match.spotify_search}" target="_blank" class="spotify-link">
                <i class="fab fa-spotify"></i> Szukaj na Spotify
            </a>
        </div>
    `;
    
    return card;
}

function getConfidenceClass(confidence) {
    if (confidence >= 80) return 'high';
    if (confidence >= 50) return 'medium';
    return 'low';
}

function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return text.replace(/[&<>"']/g, function(m) { return map[m]; });
}

function showLoading() {
    document.getElementById('loadingSection').style.display = 'block';
    document.getElementById('resultsSection').style.display = 'none';
    document.getElementById('errorSection').style.display = 'none';
    
    // Scroll to loading
    document.getElementById('loadingSection').scrollIntoView({ behavior: 'smooth' });
}

function hideLoading() {
    document.getElementById('loadingSection').style.display = 'none';
}

function showError(message) {
    const errorSection = document.getElementById('errorSection');
    const errorText = document.getElementById('errorText');
    
    errorText.textContent = message;
    errorSection.style.display = 'block';
    errorSection.scrollIntoView({ behavior: 'smooth' });
}

function hideError() {
    document.getElementById('errorSection').style.display = 'none';
}

// Clear results when starting new analysis
function clearResults() {
    document.getElementById('resultsSection').style.display = 'none';
    document.getElementById('errorSection').style.display = 'none';
}

// Add click handler to drop zone for file selection
document.getElementById('fileDropZone').addEventListener('click', function() {
    document.getElementById('fileInput').click();
});