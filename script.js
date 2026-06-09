// ===============================
// TaskManagePro - script.js
// ===============================

// Wait until page loads
document.addEventListener("DOMContentLoaded", function () {

    console.log("TaskManagePro Loaded Successfully!");

    // ----------------------------
    // Search Tasks
    // ----------------------------

    const searchInput = document.getElementById("searchInput");

    if (searchInput) {

        searchInput.addEventListener("keyup", function () {

            const value = searchInput.value.toLowerCase();

            const rows = document.querySelectorAll("tbody tr");

            rows.forEach(function (row) {

                if (row.innerText.toLowerCase().includes(value)) {

                    row.style.display = "";

                } else {

                    row.style.display = "none";

                }

            });

        });

    }

    // ----------------------------
    // Priority Filter
    // ----------------------------

    const priorityFilter = document.getElementById("priorityFilter");

    if (priorityFilter) {

        priorityFilter.addEventListener("change", function () {

            filterTable();

        });

    }

    // ----------------------------
    // Status Filter
    // ----------------------------

    const statusFilter = document.getElementById("statusFilter");

    if (statusFilter) {

        statusFilter.addEventListener("change", function () {

            filterTable();

        });

    }

    function filterTable() {

        const priority =
            priorityFilter ? priorityFilter.value.toLowerCase() : "";

        const status =
            statusFilter ? statusFilter.value.toLowerCase() : "";

        const rows = document.querySelectorAll("tbody tr");

        rows.forEach(function (row) {

            const text = row.innerText.toLowerCase();

            let show = true;

            if (priority && !text.includes(priority)) {

                show = false;

            }

            if (status && !text.includes(status)) {

                show = false;

            }

            row.style.display = show ? "" : "none";

        });

    }

    // ----------------------------
    // Confirm Delete
    // ----------------------------

    const deleteButtons =
        document.querySelectorAll(".delete-btn");

    deleteButtons.forEach(function (button) {

        button.addEventListener("click", function (event) {

            const confirmDelete =
                confirm("Are you sure you want to delete this task?");

            if (!confirmDelete) {

                event.preventDefault();

            }

        });

    });

    // ----------------------------
    // Auto-hide Alerts
    // ----------------------------

    const alerts =
        document.querySelectorAll(".alert");

    alerts.forEach(function (alert) {

        setTimeout(function () {

            alert.style.transition = "0.5s";

            alert.style.opacity = "0";

            setTimeout(function () {

                alert.remove();

            }, 500);

        }, 3000);

    });

    // ----------------------------
    // Password Visibility
    // ----------------------------

    const toggleButton =
        document.getElementById("togglePassword");

    if (toggleButton) {

        toggleButton.addEventListener("click", function () {

            const password =
                document.getElementById("password");

            if (password.type === "password") {

                password.type = "text";

            } else {

                password.type = "password";

            }

        });

    }

    // ----------------------------
    // Smooth Fade Animation
    // ----------------------------

    const cards =
        document.querySelectorAll(".card");

    cards.forEach(function (card, index) {

        card.style.opacity = "0";

        setTimeout(function () {

            card.style.transition = "0.5s";

            card.style.opacity = "1";

        }, index * 150);

    });

});