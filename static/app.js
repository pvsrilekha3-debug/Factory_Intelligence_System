const dropzone = document.querySelector('.dropzone');
const fileInput = document.querySelector('#file-input');
const chooseButton = document.querySelector('#choose-file');
const uploadForm = document.querySelector('#upload-form');
const answerCard = document.querySelector('#answer-card');

if (dropzone && fileInput && chooseButton) {
    dropzone.addEventListener('click', () => fileInput.click());

    dropzone.addEventListener('dragover', (event) => {
        event.preventDefault();
        dropzone.classList.add('dragover');
    });

    dropzone.addEventListener('dragleave', () => {
        dropzone.classList.remove('dragover');
    });

    dropzone.addEventListener('drop', (event) => {
        event.preventDefault();
        dropzone.classList.remove('dragover');
        const files = event.dataTransfer.files;
        if (!files || files.length === 0) return;

        const file = files[0];
        if (file.type !== 'application/pdf') {
            alert('Please upload a PDF file only.');
            return;
        }
        if (fileInput instanceof HTMLInputElement) {
            const dataTransfer = new DataTransfer();
            dataTransfer.items.add(file);
            fileInput.files = dataTransfer.files;
        }
        uploadForm.requestSubmit();
    });

    chooseButton.addEventListener('click', (event) => {
        event.stopPropagation();
        fileInput.click();
    });

    fileInput.addEventListener('change', () => {
        if (fileInput.files && fileInput.files.length > 0) {
            const fileName = fileInput.files[0].name;
            const label = dropzone.querySelector('p');
            if (label) {
                label.textContent = `Ready to upload: ${fileName}`;
            }
        }
    });
}

const deleteButtons = document.querySelectorAll('.delete-btn');
if (deleteButtons) {
    deleteButtons.forEach((button) => {
        button.addEventListener('click', (event) => {
            const fileItem = button.closest('.file-item');
            if (!fileItem) return;
            const fileName = fileItem.dataset.filename;
            const confirmed = confirm(`Delete ${fileName}? This cannot be undone.`);
            if (!confirmed) {
                event.preventDefault();
            }
        });
    });
}

const navLinks = document.querySelectorAll('.nav-link');
const sections = document.querySelectorAll('[data-section]');
const acknowledgeButton = document.querySelector('#acknowledge-btn');

if (navLinks.length > 0) {
    navLinks.forEach((navLink) => {
        navLink.addEventListener('click', () => {
            navLinks.forEach((link) => link.classList.remove('active'));
            navLink.classList.add('active');
            const target = navLink.dataset.section;
            sections.forEach((section) => {
                if (section.dataset.section === target) {
                    section.hidden = false;
                } else {
                    section.hidden = true;
                }
            });
        });
    });
}

if (acknowledgeButton) {
    acknowledgeButton.addEventListener('click', () => {
        const toast = document.createElement('div');
        toast.className = 'toast-notice';
        toast.textContent = 'All alarms acknowledged. System running normally.';
        document.body.appendChild(toast);
        setTimeout(() => {
            toast.classList.add('visible');
        }, 20);
        setTimeout(() => {
            toast.classList.remove('visible');
            setTimeout(() => toast.remove(), 300);
        }, 3200);
    });
}

if (answerCard) {
    const answerText = answerCard.dataset.answer || '';
    const defaultText = 'Ask a question above to generate an analysis...';
    if (answerText.trim() && answerText.trim() !== defaultText) {
        const characters = answerText.split('');
        answerCard.textContent = '';
        characters.forEach((character, index) => {
            const span = document.createElement('span');
            span.textContent = character;
            span.style.opacity = '0';
            span.style.transition = 'opacity 0.12s ease';
            answerCard.appendChild(span);
            setTimeout(() => {
                span.style.opacity = '1';
            }, 30 * index);
        });
    }
}
