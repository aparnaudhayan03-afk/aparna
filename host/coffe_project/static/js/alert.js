<script>
document.addEventListener("DOMContentLoaded", function () {
    const okBtn = document.getElementById("okBtn");
    const cancelBtn = document.getElementById("cancelBtn");
    const alertBox = document.getElementById("coffeeAlert");

    function closeAlert() {
        if (alertBox) {
            alertBox.style.display = "none";
        }
    }

    okBtn.addEventListener("click", closeAlert);
    cancelBtn.addEventListener("click", closeAlert);
});
</script>