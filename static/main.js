document.addEventListener('DOMContentLoaded', function () {
    const form = document.querySelector('form');
    if (!form) return;
    form.addEventListener('submit', function (e) {
        const inputs = form.querySelectorAll('input');
        let valid = true;
        inputs.forEach(function (input) {
            if (!input.value) {
                valid = false;
                input.style.borderColor = '#dc2626';
            } else {
                input.style.borderColor = '';
            }
        });
        if (!valid) {
            e.preventDefault();
            alert('Please fill in all fields!');
        }
    });
});

function autofill() {
    const fields = {
        temp: 31,
        humidity: 74,
        cloud_cover: 44,
        annual_rainfall: 4000,
        jan_feb: 90,
        mar_may: 600,
        jun_sep: 2800,
        oct_dec: 584,
        avgjune: 263,
        sub: 577
    };
    Object.keys(fields).forEach(function (id) {
        const el = document.getElementById(id);
        if (el) {
            el.value = fields[id];
            el.style.borderColor = '#0369a1';
        }
    });
}