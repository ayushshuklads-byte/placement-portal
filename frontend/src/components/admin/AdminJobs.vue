<template>
  <AdminLayout>

    <h2>Job Drives</h2>

    <!-- Search -->
    <input 
      v-model="search" 
      placeholder="Search jobs..." 
      class="form-control mt-3"
    />

    <h4 class="mt-4">Pending Jobs</h4>

    <table class="table mt-2">
      <thead>
        <tr>
          <th>Title</th>
          <th>Company</th>
          <th>Action</th>
        </tr>
      </thead>

      <tbody>
        <tr v-for="job in pendingJobs" :key="job.job_id">
          <td>{{ job.job_title }}</td>
          <td>{{ job.company_name }}</td>

          <td>
            <button 
              class="btn btn-sm btn-success"
              @click="approve(job)"
            >
              Approve
            </button>
          </td>
        </tr>
      </tbody>
    </table>

    <p v-if="pendingJobs.length === 0" class="text-muted">
      No pending jobs
    </p>

    <!-- 🟢 Approved Jobs -->
    <h4 class="mt-5">Approved Jobs</h4>

    <table class="table mt-2">
      <thead>
        <tr>
          <th>Title</th>
          <th>Company</th>
          <th>View</th>
        </tr>
      </thead>

      <tbody>
        <tr v-for="job in approvedJobs" :key="job.job_id">

          <td>{{ job.job_title }}</td>
          <td>{{ job.company_name }}</td>

          <td>
            <button 
              class="btn btn-sm btn-primary"
              @click="$router.push(`/admin/job/${job.job_id}`)"
            >
              View
            </button>
          </td>

        </tr>
      </tbody>
    </table>

    <p v-if="approvedJobs.length === 0" class="text-muted">
      No approved jobs
    </p>

  </AdminLayout>
</template>

 <script>
import AdminLayout from "./AdminLayout.vue"

export default {
  components: {
    AdminLayout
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
    },

    pendingJobs() {
      return this.filteredJobs.filter(j => j.status !== "Approved")
    },

    approvedJobs() {
      return this.filteredJobs.filter(j => j.status === "Approved")
    }
  },

  async mounted() {
    this.fetchJobs()
  },

  methods: {

    async fetchJobs() {
      const token = localStorage.getItem("token")

      const res = await fetch("http://127.0.0.1:5000/admin/jobs", {
        headers: {
          Authorization: "Bearer " + token
        }
      })

      const data = await res.json()
      this.jobs = data
    },

    async approve(job) {
      const token = localStorage.getItem("token")

      await fetch(`http://127.0.0.1:5000/admin/approve-job/${job.job_id}`, {
        method: "PUT",
        headers: {
          Authorization: "Bearer " + token
        }
      })

      this.fetchJobs()
    }

  }
}
</script>