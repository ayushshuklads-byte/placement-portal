<template>
  <AdminLayout>

    <h3>Job Details</h3>

    <div class="d-flex gap-4 mt-4">

      <!-- LEFT: JOB -->
      <div class="card p-3" style="flex: 4;">

        <h4>{{ job.job_title }}</h4>
        <p><strong>Company:</strong> {{ job.company_name }}</p>

        <p><strong>Location:</strong> {{ job.job_location }}</p>
        <p><strong>Salary:</strong> {{ job.Salary }}</p>
        <p><strong>Deadline:</strong> {{ job.deadline }}</p>

        <p><strong>Description:</strong></p>
        <p>{{ job.job_description }}</p>

      </div>

      <!-- RIGHT: APPLICATIONS -->
      <div class="card p-3" style="flex: 6;">

        <h5>Applications ({{ applications.length }})</h5>

        <table class="table mt-3">
          <thead>
            <tr>
              <th>Student</th>
              <th>Status</th>
            </tr>
          </thead>

          <tbody>
            <tr v-for="app in applications" :key="app.application_id">
              <td>{{ app.student_name }}</td>
              <td>{{ app.status }}</td>
            </tr>
          </tbody>
        </table>

      </div>

    </div>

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
      job: {},
      applications: []
    }
  },

  async mounted() {
    this.fetchData()
  },

  methods: {

    async fetchData() {
      const token = localStorage.getItem("token")
      const job_id = this.$route.params.id

      const res = await fetch(`http://127.0.0.1:5000/admin/job/${job_id}`, {
        headers: {
          Authorization: "Bearer " + token
        }
      })

      const data = await res.json()

      this.job = data.job
      this.applications = data.applications
    
      console.log("API DATA:", data)
    }


  }
}
</script>