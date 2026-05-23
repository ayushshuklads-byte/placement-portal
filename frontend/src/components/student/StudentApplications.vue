<template>
  <StudentLayout>

    <h2>My Applications</h2>

    <div class="mt-4">

      <table class="table table-bordered">
        <thead>
          <tr>
            <th>Job</th>
            <th>Company</th>
            <th>Status</th>
            <th>Applied Date</th>
          </tr>
        </thead>

        <tbody>
          <tr v-for="app in applications" :key="app.job_title">
            <td>{{ app.job_title }}</td>
            <td>{{ app.company_name }}</td>
            <td>
              <span class="badge bg-primary">{{ app.status }}</span>
            </td>
            <td>{{ app.applied_date }}</td>
          </tr>
        </tbody>
      </table>

    </div>

  </StudentLayout>
</template>

<script>
import StudentLayout from "./StudentLayout.vue"

export default {
  components: { StudentLayout },

  data() {
    return {
      applications: []
    }
  },

  async mounted() {
    this.fetchApplications()
  },

  methods: {
    async fetchApplications() {
      const token = localStorage.getItem("token")

      const res = await fetch("http://127.0.0.1:5000/student/applications", {
        headers: {
          Authorization: "Bearer " + token
        }
      })

      const data = await res.json()
      this.applications = data
    }
  }
}
</script>