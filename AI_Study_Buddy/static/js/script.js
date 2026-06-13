// Drop zone for file upload
const dropZone = document.getElementById('dropZone');
const fileInput = document.getElementById('pdf_file');
const fileSelected = document.getElementById('fileSelected');

if (dropZone) {
  dropZone.addEventListener('dragover', e => {
    e.preventDefault();
    dropZone.classList.add('drag-over');
  });
  dropZone.addEventListener('dragleave', () => dropZone.classList.remove('drag-over'));
  dropZone.addEventListener('drop', e => {
    e.preventDefault();
    dropZone.classList.remove('drag-over');
    const file = e.dataTransfer.files[0];
    if (file && file.type === 'application/pdf') {
      const dt = new DataTransfer();
      dt.items.add(file);
      fileInput.files = dt.files;
      showFileSelected(file.name);
    }
  });
  fileInput.addEventListener('change', () => {
    if (fileInput.files[0]) showFileSelected(fileInput.files[0].name);
  });
  function showFileSelected(name) {
    fileSelected.textContent = '\u2713 Selected: ' + name;
    fileSelected.style.display = 'block';
  }
}
