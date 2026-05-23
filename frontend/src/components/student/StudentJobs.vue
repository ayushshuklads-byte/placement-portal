<template>
  <StudentLayout>

    <h2>Job Opportunities</h2>

    <!-- Search -->
    <input 
      v-model="search"
      placeholder="Search jobs..."
      class="form-control mt-3"
    />

    <!-- Jobs List -->
    <div class="mt-4">

      <div 
        v-for="job in filteredJobs" 
        :key="job.job_id"
        class="card p-3 mb-3"
      >

        <h5>{{ job.job_title }}</h5>
        <p class="text-muted">
          {{ job.company_name }} • {{ job.location }}
        </p>

        <p><strong>Salary:</strong> {{ job.salary }}</p>

        <!-- 🔥 STATUS / APPLY -->
       <div>

  <!-- Apply -->
  <button 
    v-if="!job.application_status"
    class="btn btn-primary btn-sm"
    @click="apply(job.job_id)"
  >
    Apply
  </button>

  <!-- Applied -->
  <span 
    v-else-if="job.application_status === 'Applied'"
    class="badge bg-secondary"
  >
    Applied
  </span>

  <!-- Shortlisted -->
  <span 
    v-else-if="job.application_status === 'Shortlisted'"
    class="badge bg-warning text-dark"
  >
    Shortlisted
  </span>

  <!-- Selected -->
  <span 
    v-else-if="job.application_status === 'Selected'"
    class="badge bg-success"
  >
    Selected
  </span>

  <!-- Rejected -->
  <span 
    v-else-if="job.application_status === 'Rejected'"
    class="badge bg-danger"
  >
    Rejected
  </span>

</div>

      </div>

    </div>

  </StudentLayout>
</template>

<script>
import StudentLayout from "./StudentLayout.vue"

export default {
  components: {
    StudentLayout
  },

  data() {
    return {
      jobs: [],
      search: ""
    }
  },

  computed: {
    filteredJobs() {
      if (!this.search) return this.jobs

      const term = this.search.toLowerCase()

      return this.jobs.filter(j =>
        (j.job_title || "").toLowerCase().includes(term) ||
        (j.company_name || "").toLowerCase().includes(term)
      )
    }
  },

  async mounted() {
    this.fetchJobs()
  },

  methods: {

    async fetchJobs() {
      const token = localStorage.getItem("token")

      const res = await fetch("http://127.0.0.1:5000/student/jobs", {
        headers: {
          Authorization: "Bearer " + token
        }
      })

      const data = await res.json()
      this.jobs = data
    },

    async apply(job_id) {
      const token = localStorage.getItem("token")

      await fetch(`http://127.0.0.1:5000/student/apply/${job_id}`, {
        method: "POST",
        headers: {
          Authorization: "Bearer " + token
        }
      })

      this.fetchJobs() // refresh
    }

  }
}
</script>