<template>
  <CompanyLayout>

    <h2>Job Drives</h2>

    <!-- CREATE JOB -->
    <div class="card p-4 mt-3">

      <h4>Create Job</h4>

      <div class="row">

        <div class="col-md-6">
          <input v-model="form.title" placeholder="Job Title" class="form-control mb-2" />
        </div>

        <div class="col-md-6">
          <input v-model="form.location" placeholder="Location" class="form-control mb-2" />
        </div>

        <div class="col-md-6">
          <input v-model="form.salary" placeholder="Salary" class="form-control mb-2" />
        </div>

        <div class="col-md-6">
          <input v-model="form.deadline" type="date" class="form-control mb-2" />
        </div>

      </div>

      <textarea 
        v-model="form.description" 
        placeholder="Job Description"
        class="form-control mb-3"
      ></textarea>

      <button class="btn btn-primary" @click="createJob">
        Create Job
      </button>

      <p class="mt-2 text-success">{{ message }}</p>

    </div>

    <!-- JOB LIST -->
    <div class="mt-5">

      <h4>Your Jobs</h4>

      <p v-if="jobs.length === 0" class="text-muted">
        No jobs created yet.
      </p>

      <div v-else class="list-group mt-3">

        <div 
          v-for="job in jobs" 
          :key="job.job_id"
          class="list-group-item d-flex justify-content-between align-items-center"
        >

          <div>
            <strong>{{ job.title }}</strong><br>

            <span 
              class="badge"
              :class="job.status === 'Approved' ? 'bg-success' : 'bg-warning'"
            >
              {{ job.status }}
            </span>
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
      jobs: [],
      message: "",
      form: {
        title: "",
        location: "",
        salary: "",
        deadline: "",
        description: ""
      }
    }
  },

  async mounted() {
    this.fetchJobs()
  },

  methods: {

    async fetchJobs() {
      const token = localStorage.getItem("token")

      const res = await fetch("http://127.0.0.1:5000/company/dashboard", {
        headers: {
          Authorization: "Bearer " + token
        }
      })

      const data = await res.json()
      this.jobs = data.jobs || []
    },

    async createJob() {
      const token = localStorage.getItem("token")

      const res = await fetch("http://127.0.0.1:5000/company/create-job", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: "Bearer " + token
        },
        body: JSON.stringify({
          job_title: this.form.title,
          job_description: this.form.description,
          job_requirements: "Basic skills",
          job_location: this.form.location,
          salary: this.form.salary,
          deadline: this.form.deadline
        })
      })

      const data = await res.json()

      if (res.ok) {
        this.message = "Job created successfully ✅"

        // reset form
        this.form = {
          title: "",
          location: "",
          salary: "",
          deadline: "",
          description: ""
        }

        this.fetchJobs()
      } else {
        this.message = data.error
      }
    }

  }
}
</script>