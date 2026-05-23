<template>
  <CompanyLayout>

    <h4>Job Drive Details</h4>

    <div class="d-flex gap-4 mt-4">

      <!-- LEFT -->
      <div class="card p-3" style="flex: 4;">

        <h3>{{ job.job_title }}</h3>
        <p class="text-muted">{{ job.job_location }}</p>

        <p><strong>Salary:</strong> {{ job.Salary }}</p>
        <p><strong>Deadline:</strong> {{ job.deadline }}</p>

        <p><strong>Description:</strong></p>
        <p>{{ job.job_description }}</p>

        <p><strong>Requirements:</strong></p>
        <p>{{ job.job_requirements }}</p>

        <!-- Actions -->
       <div class="d-flex gap-2 mt-3">

  <!-- IF JOB ACTIVE -->
  <template v-if="job.is_active">

    <button 
      v-if="!editing"
      class="btn btn-warning btn-sm"
      @click="toggleEdit"
    >
      Edit
    </button>

    <button 
      class="btn btn-danger btn-sm"
      @click="closeJob"
    >
      Close
    </button>

  </template>

  <!-- IF JOB CLOSED -->
  <template v-else>
    <span class="badge bg-danger fs-6">
      Closed
    </span>
  </template>

</div>

        <!-- EDIT FORM -->
        <div v-if="editing" class="mt-3">

          <input v-model="form.job_title" class="form-control mb-2" />
          <input v-model="form.job_location" class="form-control mb-2" />
         <input v-model="form.salary" />
          <input v-model="form.deadline" type="date" class="form-control mb-2" />

          <textarea v-model="form.job_description" class="form-control mb-2"></textarea>
          <textarea v-model="form.job_requirements" class="form-control mb-2"></textarea>

          <div class="d-flex gap-2">
            <button class="btn btn-success btn-sm" @click="updateJob">
              Save
            </button>

            <button class="btn btn-secondary btn-sm" @click="cancelEdit">
              Cancel
            </button>
          </div>

        </div>

      </div>

      <!-- RIGHT -->
  <div class="card shadow-sm p-3" style="flex: 6;">

  <h5>Applications ({{ applications.length }})</h5>

  <div class="table-responsive">

    <table class="table table-hover align-middle mt-3">
      <thead class="table-dark">
        <tr>
          <th>Student</th>
          <th>Email</th>
          <th>Resume</th>
          <th>Status</th>
          <th class="text-center">Action</th>
        </tr>
      </thead>

      <tbody>
        <tr v-for="app in applications" :key="app.application_id">

          <td class="fw-semibold">{{ app.student_name }}</td>
          <td class="text-muted">{{ app.email }}</td>

          <td>
            <span v-if="!app.resume" class="badge bg-secondary">No Resume</span>
            <a v-else 
              :href="'http://127.0.0.1:5000/' + app.resume" 
              target="_blank"
              class="btn btn-sm btn-outline-primary"
            >
              View
            </a>
          </td>

          <td>
            <span class="badge bg-secondary" v-if="app.status === 'Applied'">Applied</span>
            <span class="badge bg-warning text-dark" v-else-if="app.status === 'Shortlisted'">Shortlisted</span>
            <span class="badge bg-success" v-else-if="app.status === 'Selected'">Selected</span>
            <span class="badge bg-danger" v-else-if="app.status === 'Rejected'">Rejected</span>
          </td>

         <td class="text-center">

  <!-- SELECTED -->
  <span 
    v-if="app.status === 'Selected'" 
    class="badge bg-success"
  >
    Already Selected
  </span>

  <!-- REJECTED -->
  <span 
    v-else-if="app.status === 'Rejected'" 
    class="badge bg-danger"
  >
    Rejected for job
  </span>

  <!-- SHORTLISTED -->
  <div v-else-if="app.status === 'Shortlisted'" class="btn-group">

    <button 
      class="btn btn-sm btn-outline-success"
      @click="updateStatus(app.application_id, 'Selected')"
    >
      Select
    </button>

    <button 
      class="btn btn-sm btn-outline-danger"
      @click="updateStatus(app.application_id, 'Rejected')"
    >
      Reject
    </button>

  </div>

  <!-- APPLIED -->
  <div v-else class="btn-group">

    <button 
      class="btn btn-sm btn-outline-warning"
      @click="updateStatus(app.application_id, 'Shortlisted')"
    >
      Shortlist
    </button>

    <button 
      class="btn btn-sm btn-outline-success"
      @click="updateStatus(app.application_id, 'Selected')"
    >
      Select
    </button>

    <button 
      class="btn btn-sm btn-outline-danger"
      @click="updateStatus(app.application_id, 'Rejected')"
    >
      Reject
    </button>

  </div>

</td>

        </tr>
      </tbody>
    </table>

  </div>

</div>

    </div>

  </CompanyLayout>
</template>

<script>
import CompanyLayout from "./CompanyLayout.vue"

export default {
  components: { CompanyLayout },

  data() {
    return {
      job: {},
      applications: [],
      editing: false,
      form: {}
    }
  },

  async mounted() {
    this.fetchData()
  },

  methods: {

    async fetchData() {
      const token = localStorage.getItem("token")
      const job_id = this.$route.params.id

      const res = await fetch(`http://127.0.0.1:5000/company/job/${job_id}`, {
        headers: {
          Authorization: "Bearer " + token
        }
      })

      const data = await res.json()

      this.job = data.job
      this.applications = data.applications

      this.form = { ...data.job }

      // 🔥 FIX DATE FORMAT
      if (this.form.deadline) {
        this.form.deadline = this.form.deadline.split(" ")[0]
      }
    },
    async updateStatus(id, status) {
  const token = localStorage.getItem("token")

  await fetch(`http://127.0.0.1:5000/company/update-application/${id}`, {
    method: "PUT",
    headers: {
      "Content-Type": "application/json",
      Authorization: "Bearer " + token
    },
    body: JSON.stringify({ status })
  })

  this.fetchData()
},

    toggleEdit() {
      this.editing = true
    },

    cancelEdit() {
      this.editing = false
      this.fetchData()
    },

    async updateJob() {
      const token = localStorage.getItem("token")
      const job_id = this.$route.params.id

      const res = await fetch(`http://127.0.0.1:5000/company/job/${job_id}`, {
        method: "PUT",
        headers: {
          "Content-Type": "application/json",
          Authorization: "Bearer " + token
        },
        body: JSON.stringify(this.form)
      })

      if (res.ok) {
        this.editing = false
        this.fetchData()
      }
    },

    async closeJob() {
      const token = localStorage.getItem("token")
      const job_id = this.$route.params.id

      await fetch(`http://127.0.0.1:5000/company/job/${job_id}/close`, {
        method: "PUT",
        headers: {
          Authorization: "Bearer " + token
        }
      })

      this.fetchData()
    }

  }
}
</script>