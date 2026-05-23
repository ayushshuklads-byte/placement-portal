<template>
  <AdminLayout>

    <h2>Admin Dashboard</h2>

    <div class="row mt-4">

      <div class="col-md-3">
        <div class="card p-3 text-center">
          <h5>Students</h5>
          <h3>{{ data.students?.total }}</h3>
        </div>
      </div>

      <div class="col-md-3">
        <div class="card p-3 text-center">
          <h5>Companies</h5>
          <h3>{{ data.companies?.total }}</h3>
        </div>
      </div>

      <div class="col-md-3">
        <div class="card p-3 text-center">
          <h5>Jobs</h5>
          <h3>{{ data.jobs?.total }}</h3>
        </div>
      </div>

      <div class="col-md-3">
        <div class="card p-3 text-center">
          <h5>Applications</h5>
          <h3>{{ data.applications?.total }}</h3>
        </div>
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
      data: {}
    }
  },
  async mounted() {
    const token = localStorage.getItem("token")

    const res = await fetch("http://127.0.0.1:5000/admin/dashboard", {
      headers: {
        "Authorization": "Bearer " + token
      }
    })

    const result = await res.json()
    this.data = result
  }
}
</script>