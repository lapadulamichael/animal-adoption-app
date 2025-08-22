document.getElementById('adoption-form').addEventListener('submit', function(event) {
    event.preventDefault();  // Empêche l'envoi du formulaire si une erreur est détectée

    let isValid = true;

    const errorMessages = document.querySelectorAll('.error-message');
    errorMessages.forEach(function(message) {
        message.textContent = '';
    });

    const nom = document.getElementById('nom').value;
    if (nom.length < 3 || nom.length > 20 || nom.includes(',')) {
        document.getElementById('nom-error').textContent = "Le nom doit avoir entre 3 et 20 caractères et ne peut pas contenir de virgule.";
        isValid = false;
    }
    const espece = document.getElementById('espece').value;
    if (espece.includes(',') || !espece) {
        document.getElementById('espece-error').textContent = "L'espece ne peut pas être vide ou contenir de virgule.";
        isValid = false;
    }
    const race = document.getElementById('race').value;
    if (race.includes(',') || !race) {
        document.getElementById('race-error').textContent = "La race ne peut pas être vide ou contenir de virgule.";
        isValid = false;
    }

    const age = document.getElementById('age').value;
    if (age < 0 || age > 30 || isNaN(age) || !age) {
        document.getElementById('age-error').textContent = "L'âge doit être entre 0 et 30.";
        isValid = false;
    }

    const desc = document.getElementById('description').value;
    if (desc.includes(',') || !desc) {
        document.getElementById('description-error').textContent = "La description ne peut pas être vide ou contenir de virgule.";
        isValid = false;
    }

    const courriel = document.getElementById('courriel').value;
    const emailRegex = /^[a-zA-Z0-9._-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,6}$/;
    if (!emailRegex.test(courriel)) {
        document.getElementById('courriel-error').textContent = "L'adresse courriel doit être valide et ne peut pas être être vide.";
        isValid = false;
    }
    if (courriel.includes(',')) {
        document.getElementById('courriel-error').textContent = "Le courriel ne peut pas contenir de virgule.";
        isValid = false;
    }

    const adresse = document.getElementById('adresse').value;
    const ville = document.getElementById('ville').value;
    const cp = document.getElementById('cp').value;
    const cpRegex = /^[A-Za-z]\d[A-Za-z] \d[A-Za-z]\d$/;  // Code postal canadien (ex: H2X 1X5)
    if (!adresse || !ville || !cp || !cpRegex.test(cp)) {
        document.getElementById('adresse-group-error').textContent = "L'adresse, la ville et le code postal sont requis et le code postal doit être valide.";
        isValid = false;
    }

    if (isValid) {
        this.submit();
    }
});