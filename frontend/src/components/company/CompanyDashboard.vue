<template>
  <CompanyLayout>

    <h2>Company Dashboard</h2>
    <div v-if="message" class="alert alert-warning text-center mt-4">
  {{ message }}
</div>

    <!-- Stats -->
    <div class="row mt-4" v-else>

      <div class="col-md-4">
        <div class="card shadow text-center p-3">
          <h6 class="text-muted">Total Jobs</h6>
          <h2>{{ data.total_jobs }}</h2>
        </div>
      </div>

      <div class="col-md-4">
        <div class="card shadow text-center p-3">
          <h6 class="text-muted">Active Jobs</h6>
          <h2 class="text-success">{{ data.active_jobs }}</h2>
        </div>
      </div>

      <div class="col-md-4">
        <div class="card shadow text-center p-3">
          <h6 class="text-muted">Pending Jobs</h6>
          <h2 class="text-warning">{{ data.pending_jobs }}</h2>
        </div>
      </div>

    </div>

    <!-- Jobs Section -->
    <div class="mt-5">

      <div class="d-flex justify-content-between align-items-center">
        <h4>Your Job Drives</h4>

        <button 
          class="btn btn-primary"
          @click="$router.push('/company/jobs')"
        >
          Manage Jobs
        </button>
      </div>

      <!-- Empty -->
      <p v-if="!data.jobs || data.jobs.length === 0" class="text-muted mt-3">
        No jobs created yet.
      </p>

      <!-- Jobs List -->
      <div v-else class="list-group mt-3">

        <div 
          v-for="job in data.jobs" 
          :key="job.job_id"
          class="list-group-item d-flex justify-content-between align-items-center"
        >

          <div>
            <strong>{{ job.title }}</strong><br>
            <small 
              class="badge"
              :class="job.status === 'Approved' ? 'bg-success' : 'bg-warning'"
            >
              {{ job.status }}
            </small>
          </div>

          <button 
            class="btn btn-sm btn-outline-primary"
            @click="$router.push(`/company/job/${job.job_id}`)"
          >
            View
          </button>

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
      data: {},
      message: ""
    }
  },

  async mounted() {
    this.fetchDashboard()
  },

 methods: {
  async fetchDashboard() {
    const token = localStorage.getItem("token")

    try {
      const res = await fetch("http://127.0.0.1:5000/company/dashboard", {
        headers: {
          Authorization: "Bearer " + token
        }
      })
      console.log("TOKEN:", token)
        

      const result = await res.json()

      if (!res.ok) {
        this.message = result.error || result.msg
        return
      }

      this.data = result

    } catch (err) {
      console.error(err)
      this.message = "Server error"
    }
  }
}}
</script>