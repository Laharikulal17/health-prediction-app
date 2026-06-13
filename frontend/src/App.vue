<template>
  <div class="container mt-5">

    <div class="hero-section mb-4">

  <h1 class="display-5 fw-bold">
    🩺 Health Prediction Dashboard
  </h1>

  <p class="lead mb-0">
    AI-Powered Patient Risk Screening & Health Analytics
  </p>

</div>
<button
  class="btn btn-light"
  @click="toggleTheme"
>
  {{ darkMode ? '☀️ Light Mode' : '🌙 Dark Mode' }}
</button>
<!-- Dashboard Cards -->
<div class="row g-3 mb-4">

  <div class="col-md-3">
    <div class="card dashboard-card stat-card stat-primary">
      <div class="card-body d-flex justify-content-between align-items-center">
  <div>
    <p class="stat-title">Total Patients</p>
    <h2>{{ stats.total_patients }}</h2>
  </div>

  <div class="stat-icon">
    👥
  </div>
</div>
</div>
</div>
  <div class="col-md-3">
    <div class="card dashboard-card text-center shadow border-danger">
      <div class="card-body">
        <h5>🔴 High Risk</h5>
        <h2>{{ stats.high_risk }}</h2>
      </div>
    </div>
  </div>

  <div class="col-md-3">
    <div class="card dashboard-card text-center shadow border-warning">
      <div class="card-body">
        <h5>🟡 Moderate Risk</h5>
        <h2>{{ stats.moderate_risk }}</h2>
      </div>
    </div>
  </div>

  <div class="col-md-3">
    <div class="card dashboard-card text-center shadow border-success">
      <div class="card-body">
        <h5>🟢 Low Risk</h5>
        <h2>{{ stats.low_risk }}</h2>
      </div>
    </div>
  </div>

</div>
<div class="row g-3 mb-4">

  <div class="col-md-4">
    <div class="card text-center shadow-sm">
      <div class="card-body">
        <h6>🩸 Avg Glucose</h6>
        <h3>{{ averages.glucose }}</h3>
      </div>
    </div>
  </div>

  <div class="col-md-4">
    <div class="card text-center shadow-sm">
      <div class="card-body">
        <h6>❤️ Avg Cholesterol</h6>
        <h3>{{ averages.cholesterol }}</h3>
      </div>
    </div>
  </div>

  <div class="col-md-4">
    <div class="card text-center shadow-sm">
      <div class="card-body">
        <h6>🧪 Avg Haemoglobin</h6>
        <h3>{{ averages.haemoglobin }}</h3>
      </div>
    </div>
  </div>

</div>
<hr class="my-4">

<!-- Add Patient + Chart -->
<div class="row g-4 mb-4">

  <!-- Add Patient -->
  <div class="col-lg-6 d-flex">

    <div class="card chart-card h-100">
      <div class="card-body">

        <h4 class="fw-bold mb-4">
          👤  Add Patient
        </h4>

        <div class="row g-3">

          <div class="col-md-6">
            <input
              v-model="form.full_name"
              class="form-control"
              placeholder="Full Name"
            >
          </div>

          <div class="col-md-6">
            <input
              v-model="form.email"
              type="email"
              class="form-control"
              placeholder="Email"
            >
          </div>

          <div class="col-md-6">
            <input
              v-model="form.dob"
              type="date"
              class="form-control"
            >
          </div>

          <div class="col-md-6">
            <input
              v-model="form.glucose"
              type="number"
              class="form-control"
              placeholder="Glucose"
            >
          </div>

          <div class="col-md-6">
            <input
              v-model="form.haemoglobin"
              type="number"
              class="form-control"
              placeholder="Haemoglobin"
            >
          </div>

          <div class="col-md-6">
            <input
              v-model="form.cholesterol"
              type="number"
              class="form-control"
              placeholder="Cholesterol"
            >
          </div>

          <div class="col-12">
            <button
              class="btn btn-success w-100"
              @click="addPatient"
            >
              Add Patient
            </button>
          </div>

        </div>

      </div>
    </div>

  </div>

  <!-- Chart -->
  <div class="col-lg-6">

    <div class="card chart-card h-100">

      <div class="card-body">

        <h4 class="mb-3">
          📊 Risk Distribution
        </h4>

        <div
          style="
            max-width:350px;
            margin:auto;
          "
        >
          <canvas id="riskChart"></canvas>
        </div>

      </div>

    </div>

  </div>

</div>

    <!-- Search & Filter -->
    <!-- Search & Filter Card -->
<div class="card shadow-sm mb-4">

  <div class="card-body">

    <h5 class="mb-3">
      🔍 Search & Filter Patients
    </h5>

    <div class="row g-2">

      <div class="col-md-6">
        <input
          v-model="search"
          class="form-control"
          placeholder="Search patient name..."
        >
      </div>

      <div class="col-md-3">
        <select
          v-model="risk"
          class="form-select"
        >
          <option value="">All Risks</option>
          <option value="High Risk">High Risk</option>
          <option value="Moderate Risk">Moderate Risk</option>
          <option value="Low Risk">Low Risk</option>
        </select>
      </div>

      <div class="col-md-2">
        <button
          class="btn btn-primary w-100"
          @click="loadPatients"
        >
          Search
        </button>
      </div>

      <div class="col-md-1">
        <button
          class="btn btn-success w-100"
          @click="exportCSV"
        >
          CSV
        </button>
      </div>

    </div>

  </div>
</div>
      

      

    <!-- Chart -->
    

    <!-- Patient Table -->
<div class="table-responsive table-card shadow-lg">
  <div class="card shadow-sm mb-4">

  <div class="card-body">

    <h4 class="mb-3">
      🕒 Recent Activity
    </h4>

    <ul class="list-group">

      <li
        v-for="activity in activities"
        :key="activity.id"
        class="list-group-item"
      >
        {{ activity.message }}
      </li>

      <li
        v-if="activities.length === 0"
        class="list-group-item text-muted"
      >
        No recent activity
      </li>

    </ul>

  </div>

</div>
  <h3 class="fw-bold mb-3">
📋 Patient Records
</h3>
      <table class="table table-bordered table-striped table-hover">

        <thead class="table-dark">
          <tr>
            <th>Name</th>
            <th>Email</th>
            <th>Glucose</th>
            <th>Cholesterol</th>
            <th>Prediction</th>
            <th>Risk Score</th>
            <th>Remarks</th>
            <th>Actions</th>
          </tr>
        </thead>

        <tbody>
          <tr v-if="patients.length === 0">
          <td colspan="6" class="text-center py-4">
            No patients found
          </td>
          </tr>
           <tr
    v-for="patient in patients"
    :key="patient.id"
    @click="viewPatient(patient)"
    style="cursor:pointer"
  >
            <td>{{ patient.full_name }}</td>

            <td>{{ patient.email }}</td>

            <td>{{ patient.glucose }}</td>

            <td>{{ patient.cholesterol }}</td>

            <td>
  <span
    v-if="patient.prediction === 'High Risk'"
    class="badge bg-danger"
  >
    High Risk
  </span>

  <span
    v-else-if="patient.prediction === 'Moderate Risk'"
    class="badge bg-warning text-dark"
  >
    Moderate Risk
  </span>

  <span
    v-else
    class="badge bg-success"
  >
    Low Risk
  </span>
</td>
<td>
  <div class="progress">

    <div
      class="progress-bar bg-danger"
      style="width:100%"
      v-if="patient.prediction==='High Risk'"
    >
      100%
    </div>

    <div
      class="progress-bar bg-warning text-dark"
      style="width:70%"
      v-else-if="patient.prediction==='Moderate Risk'"
    >
      70%
    </div>

    <div
      class="progress-bar bg-success"
      style="width:40%"
      v-else
    >
      40%
    </div>

  </div>
</td>

<td>{{ patient.remarks }}</td>

<td>
  <button
    class="btn btn-warning btn-sm me-2"
    @click.stop="editPatient(patient)"
  >
    Edit
  </button>

  <button
    class="btn btn-danger btn-sm"
    @click.stop="deletePatient(patient.id)"
  >
    Delete
  </button>
</td>

          </tr>

        </tbody>

      </table>

    </div>
    
<div
  v-if="showEditModal"
  class="modal-backdrop-custom"
>

  <div class="custom-modal">

    <h4 class="mb-3">
      Edit Patient
    </h4>

    <input
      v-model="editForm.full_name"
      class="form-control mb-2"
      placeholder="Full Name"
      required
    >

    <input
      v-model="editForm.email"
      class="form-control mb-2"
      placeholder="Email"
      required
    >

    <input
      v-model="editForm.glucose"
      type="number"
      class="form-control mb-2"
      placeholder="Glucose"
      required
    >

    <input
      v-model="editForm.haemoglobin"
      type="number"
      class="form-control mb-2"
      placeholder="Haemoglobin"
      required
    >

    <input
      v-model="editForm.cholesterol"
      type="number"
      class="form-control mb-3"
      placeholder="Cholesterol"
      required
    >

    <div class="text-end">

      <button
        class="btn btn-secondary me-2"
        @click="showEditModal = false"
      >
        Cancel
      </button>

      <button
        class="btn btn-primary"
        @click="updatePatient"
      >
        Save Changes
      </button>

    </div>

  </div>

</div>
  </div>
  <div
  v-if="toast.show"
  class="custom-toast"
  :class="'toast-' + toast.type"
>
  {{ toast.message }}
</div>
<div class="text-center mt-5 mb-3 text-muted">
  Health Prediction Dashboard © 2026
</div>
<div
  v-if="selectedPatient"
  class="modal-backdrop-custom"
>

  <div class="custom-modal">

    <h4 class="mb-3">
      👤 Patient Details
    </h4>

    <p><strong>Name:</strong> {{ selectedPatient.full_name }}</p>

    <p><strong>Email:</strong> {{ selectedPatient.email }}</p>

    <p><strong>DOB:</strong> {{ selectedPatient.dob }}</p>

    <p><strong>Glucose:</strong> {{ selectedPatient.glucose }}</p>

    <p><strong>Haemoglobin:</strong> {{ selectedPatient.haemoglobin }}</p>

    <p><strong>Cholesterol:</strong> {{ selectedPatient.cholesterol }}</p>

    <p>
      <strong>Prediction:</strong>
      {{ selectedPatient.prediction }}
    </p>

    <div class="text-end">

      <button
        class="btn btn-secondary"
        @click="selectedPatient = null"
      >
        Close
      </button>

    </div>

  </div>

</div>
</template>

<script setup>
let riskChart = null;
import { ref, onMounted } from "vue";
import api from "./services/api";
import Chart from "chart.js/auto";

const stats = ref({
  total_patients: 0,
  high_risk: 0,
  moderate_risk: 0,
  low_risk: 0
});

const patients = ref([]);
const averages = ref({
  glucose: 0,
  cholesterol: 0,
  haemoglobin: 0
});

const search = ref("");

const risk = ref("");

const activities = ref([]);

const form = ref({
  full_name: "",
  email: "",
  dob: "",
  glucose: "",
  haemoglobin: "",
  cholesterol: ""
});
const showEditModal = ref(false);

const editForm = ref({
  id: "",
  full_name: "",
  email: "",
  dob: "",
  glucose: "",
  haemoglobin: "",
  cholesterol: ""
});

const addActivity = (message) => {

  activities.value.unshift({
    id: Date.now(),
    message
  });

  if (activities.value.length > 10) {
    activities.value.pop();
  }

};

const loadStats = async () => {
  try {

    const response = await api.get(
      "/dashboard/stats"
    );

    stats.value = response.data;

  } catch (error) {

    console.error(error);

  }
};

const loadPatients = async () => {

  try {

    let url = "/patients?";

    if (search.value) {
      url += `search=${search.value}&`;
    }

    if (risk.value) {
      url += `risk=${risk.value}`;
    }

    const response = await api.get(url);

    patients.value = response.data;
    calculateAverages();

  } catch (error) {

    console.error(error);

  }

};

const calculateAverages = () => {
  if (!patients.value || !patients.value.length) return;

  const totalPatients = patients.value.length;

  averages.value.glucose = (
    patients.value.reduce((sum, p) => sum + Number(p?.glucose || 0), 0) / totalPatients
  ).toFixed(1);

  averages.value.cholesterol = (
    patients.value.reduce((sum, p) => sum + Number(p?.cholesterol || 0), 0) / totalPatients
  ).toFixed(1);

  averages.value.haemoglobin = (
    patients.value.reduce((sum, p) => sum + Number(p?.haemoglobin || 0), 0) / totalPatients
  ).toFixed(1);
};

const validateForm = () => {

  // Full Name Required
  if (!form.value.full_name.trim()) {
    showToast("Full Name is required", "danger");
    return false;
  }

  // Name should contain only letters and spaces
  const nameRegex = /^[A-Za-z ]+$/;

  if (!nameRegex.test(form.value.full_name)) {
    showToast(
      "Name cannot contain numbers or special characters",
      "danger"
    );
    return false;
  }

  // Email Required
  if (!form.value.email.trim()) {
    showToast("Email is required", "danger");
    return false;
  }

  // Email Validation
  const emailRegex =
    /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

  if (!emailRegex.test(form.value.email)) {
    showToast("Enter a valid email address", "danger");
    return false;
  }

  // DOB Required
  if (!form.value.dob) {
    showToast("Date of Birth is required", "danger");
    return false;
  }

  // Future DOB Check
  const today = new Date();

  if (new Date(form.value.dob) > today) {
    showToast(
      "Date of Birth cannot be in the future",
      "danger"
    );
    return false;
  }

  // Glucose Required
  if (form.value.glucose === "") {
    showToast("Glucose value is required", "danger");
    return false;
  }

  // Haemoglobin Required
  if (form.value.haemoglobin === "") {
    showToast("Haemoglobin value is required", "danger");
    return false;
  }

  // Cholesterol Required
  if (form.value.cholesterol === "") {
    showToast("Cholesterol value is required", "danger");
    return false;
  }

  return true;
};

const addPatient = async () => {
    if (!validateForm()) return;

  try {

    await api.post(
      "/patients",
      {
        full_name: form.value.full_name,
        email: form.value.email,
        dob: form.value.dob,
        glucose: Number(form.value.glucose),
        haemoglobin: Number(form.value.haemoglobin),
        cholesterol: Number(form.value.cholesterol)
      }
    );

    form.value = {
      full_name: "",
      email: "",
      dob: "",
      glucose: "",
      haemoglobin: "",
      cholesterol: ""
    };

    loadPatients();

    loadStats();

showToast(
  "Patient added successfully"
);
  } catch (error) {

    console.error(error);

    console.error("Failed to add patient");
  }

};
const editPatient = (patient) => {

  editForm.value = {
    id: patient.id,
    full_name: patient.full_name,
    email: patient.email,
    dob: patient.dob,
    glucose: patient.glucose,
    haemoglobin: patient.haemoglobin,
    cholesterol: patient.cholesterol
  };

  showEditModal.value = true;
};

const validateEditForm = () => {

  if (!editForm.value.full_name.trim()) {
    showToast("Full Name is required", "danger");
    return false;
  }

  const nameRegex = /^[A-Za-z ]+$/;

  if (!nameRegex.test(editForm.value.full_name)) {
    showToast(
      "Name cannot contain numbers or special characters",
      "danger"
    );
    return false;
  }

  const emailRegex =
    /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

  if (!emailRegex.test(editForm.value.email)) {
    showToast("Enter a valid email", "danger");
    return false;
  }

  return true;
};

const updatePatient = async () => {

  if (!validateEditForm()) return;

  try {

    await api.put(
      `/patients/${editForm.value.id}`,
      {
        full_name: editForm.value.full_name,
        email: editForm.value.email,
        dob: editForm.value.dob,
        glucose: Number(editForm.value.glucose),
        haemoglobin: Number(editForm.value.haemoglobin),
        cholesterol: Number(editForm.value.cholesterol)
      }
    );

    showEditModal.value = false;

    await loadPatients();
    await loadStats();

    addActivity(
      `🟡 ${editForm.value.full_name} updated`
    );

    showToast(
      "Patient updated successfully",
      "primary"
    );

  } catch (error) {

    console.error(error);

    showToast(
      "Failed to update patient",
      "danger"
    );

  }

};

const toast = ref({
  show: false,
  message: "",
  type: "success"
});

const showToast = (message, type = "success") => {

  toast.value = {
    show: true,
    message,
    type
  };

  setTimeout(() => {

    toast.value.show = false;

  }, 3000);

};
const selectedPatient = ref(null);

const viewPatient = (patient) => {
  selectedPatient.value = patient;
};

const deletePatient = async (id) => {
  const patient = patients.value.find(
  p => p.id === id
  );
  const confirmed = confirm(
    "Delete this patient?"
  );

  if (!confirmed) return;

  try {

    await api.delete(
      `/patients/${id}`
    );

    loadPatients();
    loadStats();
    addActivity(
  `🔴 ${patient?.full_name} deleted`
);
    showToast(
      "Patient deleted successfully",
      "danger"
    );
  } catch (error) {

    console.error(error);

  }

};
const exportCSV = () => {

  window.open(
    "http://127.0.0.1:5000/api/export/patients",
    "_blank"
  );

};

const loadChart = async () => {

  try {

    const response = await api.get(
      "/dashboard/chart-data"
    );

    const chartData = response.data;

    if (riskChart) {
      riskChart.destroy();
    }

    riskChart = new Chart(
      document.getElementById("riskChart"),
      {
        type: "doughnut",

        data: {
          labels: chartData.labels,

          datasets: [
            {
              data: chartData.values,
              backgroundColor: [
                "#dc3545",
                "#ffc107",
                "#198754"
              ]
            }
          ]
        },

        options: {
          responsive: true,

          plugins: {
            legend: {
              position: "bottom"
            }
          }
        }
      }
    );

  } catch (error) {

    console.error(error);

  }

};

onMounted(() => {

  loadStats();
  loadPatients();
  loadChart();

  setInterval(() => {

    loadStats();
    loadPatients();
    loadChart();

  }, 30000);

});
const darkMode = ref(false);

const toggleTheme = () => {

  darkMode.value = !darkMode.value;

  document.body.classList.toggle(
    "dark-mode"
  );

};
</script>
<style>

body {
  min-height: 100vh;
  background: linear-gradient(
    135deg,
    #dbeafe,
      #eef2ff,
      #f8fafc
  );
  background-attachment: fixed;
}

.hero-section {
  background: linear-gradient(
    135deg,
    #2563eb,
    #7c3aed
  );

  color: white;

  padding: 40px;

  border-radius: 20px;

  text-align: center;

  box-shadow: 0 10px 25px rgba(
    0,
    0,
    0,
    0.15
  );
}

.dashboard-card {

  border: none;

  border-radius: 16px;

  transition: all 0.3s ease;

}

.dashboard-card:hover {

  transform: translateY(-8px);

  box-shadow: 0 12px 30px rgba(
    0,
    0,
    0,
    0.15
  );

}

.card {
  border-radius: 16px;
}

.table {
  background: white;
}

.btn {
  transition: all 0.3s ease;
}

.btn:hover {
  transform: scale(1.05);
}
.table-card {

  background: white;

  padding: 0px;

  border-radius: 16px;

  box-shadow: 0 10px 25px rgba(
    0,
    0,
    0,
    0.08
  );

}

.chart-card {

  border: none;

  animation: fadeIn 1s ease;

}

.table tbody tr {

  transition: all 0.2s ease;

}

.table tbody tr:hover {

  transform: scale(1.01);

}

@keyframes fadeIn {

  from {

    opacity: 0;

    transform: translateY(20px);

  }

  to {

    opacity: 1;

    transform: translateY(0);

  }

}
.table {
  min-width: 1000px;
}

.badge {
  font-size: 0.85rem;
  padding: 8px 12px;
}
.table {
  min-width: 1000px;
}

.table td,
.table th {
  white-space: nowrap;
}

.badge {
  font-size: 0.9rem;
  padding: 8px 14px;
}

#riskChart {
  max-height: 300px;
}
.chart-card {
  height: 100%;
}

.card-body {
  padding: 20px;
}

#riskChart {
  max-width: 350px;
  max-height: 350px;
  margin: auto;
}
.modal-backdrop-custom {

  position: fixed;

  top: 0;
  left: 0;

  width: 100%;
  height: 100%;

  background: rgba(
    0,
    0,
    0,
    0.5
  );

  display: flex;

  justify-content: center;

  align-items: center;

  z-index: 9999;
}

.custom-modal {

  background: white;

  padding: 25px;

  border-radius: 16px;

  width: 500px;

  box-shadow: 0 15px 35px rgba(
    0,
    0,
    0,
    0.2
  );

  animation: fadeIn 0.3s ease;
}
.custom-toast {

  position: fixed;

  top: 20px;

  right: 20px;

  color: white;

  padding: 15px 25px;

  border-radius: 12px;

  z-index: 99999;

  font-weight: bold;

  animation: slideIn 0.4s ease;
}

.toast-success {
  background: #198754;
}

.toast-danger {
  background: #dc3545;
}

.toast-primary {
  background: #0d6efd;
}

@keyframes slideIn {

  from {
    opacity: 0;
    transform: translateX(50px);
  }

  to {
    opacity: 1;
    transform: translateX(0);
  }

}
.stat-card {
  border: none;
  border-radius: 20px;
  color: white;
}

.stat-primary {
  background: linear-gradient(135deg,#2563eb,#3b82f6);
}

.stat-title {
  margin: 0;
  font-size: 14px;
}

.stat-icon {
  font-size: 40px;
}
.table-card {
  background: white;
  border-radius: 20px;
  overflow: hidden;
}

.table thead {
  background: #111827;
}

.table tbody tr:hover {
  background: #f3f4f6;
}
.form-control,
.form-select {
  border-radius: 12px;
  padding: 12px;
}
.btn {
  border-radius: 12px;
  font-weight: 600;
}
.custom-toast {
  min-width: 300px;
  box-shadow: 0 10px 25px rgba(0,0,0,.15);
}
.dark-mode {
  background: #121212;
  color: white;
}

.dark-mode .card {
  background: #1e1e1e;
  color: white;
}
.table tbody tr {
  cursor: pointer;
}
.progress {
  height: 24px;
  border-radius: 12px;
  overflow: hidden;
  min-width: 120px;
}

.progress-bar {
  font-weight: 600;
}
</style>