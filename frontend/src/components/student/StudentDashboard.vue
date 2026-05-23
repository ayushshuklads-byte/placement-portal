<template>
  <StudentLayout>

    <!-- Header with Action -->
    <div class="d-flex justify-content-between align-items-center">
      <h2>Student Dashboard</h2>

      <button class="btn btn-success" @click="exportData">
        Export Applications
      </button>
    </div>

    <!-- Stats -->
    <div class="row mt-4">

      <div class="col-md-3">
        <div class="card p-3 text-center shadow-sm">
          <h6 class="text-muted">Total Applications</h6>
          <h2>{{ data.total_applications }}</h2>
        </div>
      </div>

      <div class="col-md-3">
        <div class="card p-3 text-center shadow-sm">
          <h6 class="text-muted">Shortlisted</h6>
          <h2 class="text-warning">{{ data.shortlisted }}</h2>
        </div>
      </div>

      <div class="col-md-3">
        <div class="card p-3 text-center shadow-sm">
          <h6 class="text-muted">Selected</h6>
          <h2 class="text-success">{{ data.selected }}</h2>
        </div>
      </div>

      <div class="col-md-3">
        <div class="card p-3 text-center shadow-sm">
          <h6 class="text-muted">Rejected</h6>
          <h2 class="text-danger">{{ data.rejected }}</h2>
        </div>
      </div>

    </div>

    <!-- Quick Actions -->
    <div class="mt-5 d-flex gap-3">

      <button 
        class="btn btn-primary"
        @click="$router.push('/student/jobs')"
      >
        Explore Jobs
      </button>

      <button 
        class="btn btn-outline-secondary mt-3"
        @click="$router.push('/student/applications')"
      >
        View Applications
      </button>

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
      data: {}
    }
  },

  async mounted() {
    this.fetchDashboard()
  },

  methods: {

    async fetchDashboard() {
      const token = localStorage.getItem("token")

      const res = await fetch("http://127.0.0.1:5000/student/dashboard", {
        headers: {
          Authorization: "Bearer " + token
        }
      })

      const result = await res.json()
      this.data = result
    },

   async exportData() {
  const token = localStorage.getItem("token")

  const res = await fetch("http://127.0.0.1:5000/student/export", {
    method: "POST",
    headers: {
      Authorization: "Bearer " + token
    }
  })

  const data = await res.json()

  if (res.ok) {
    alert("Export started, downloading in 2 seconds...")

    setTimeout(() => {
     const url = `http://127.0.0.1:5000/download/${data.filename}`

      console.log("Downloading")
  window.location.href = url

    },2000)

  } else {
    alert("Error: " + data.error)
  }
}

  }
}
</script>