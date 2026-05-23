<template>
  <AdminLayout>

    <h2>Students</h2>

    <!-- Search -->
    <input 
      v-model="search" 
      placeholder="Search students..." 
      class="form-control mt-3"
    />

    <!-- Table -->
    <table class="table mt-4">
      <thead>
        <tr>
          <th>Name</th>
          <th>Email</th>
          <th>Status</th>
          <th>Action</th>
        </tr>
      </thead>

      <tbody>
        <tr v-for="student in filteredStudents" :key="student.student_id">

          <td>{{ student.name }}</td>
          <td>{{ student.email }}</td>

          <td>
            <span 
              class="badge" 
              :class="student.is_active ? 'bg-success' : 'bg-danger'"
            >
              {{ student.is_active ? 'Active' : 'Inactive' }}
            </span>
          </td>

          <td>
            <button 
              class="btn btn-sm btn-warning"
              @click="toggleStatus(student)"
            >
              Toggle
            </button>
          </td>

        </tr>
      </tbody>
    </table>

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
      students: [],
      search: ""
    }
  },

  computed: {
    filteredStudents() {
      if (!this.search) return this.students

      const term = this.search.toLowerCase()

      return this.students.filter(s =>
        (s.name || "").toLowerCase().includes(term) ||
        (s.email || "").toLowerCase().includes(term)
      )
    }
  },

  async mounted() {
    this.fetchStudents()
  },

  methods: {
    async fetchStudents() {
      const token = localStorage.getItem("token")

      const res = await fetch("http://127.0.0.1:5000/admin/students", {
        headers: {
          Authorization: "Bearer " + token
        }
      })

      const data = await res.json()
      this.students = data
    },

    async toggleStatus(student) {
      const token = localStorage.getItem("token")

      await fetch(`http://127.0.0.1:5000/admin/student/${student.student_id}/toggle`, {
        method: "PUT",
        headers: {
          Authorization: "Bearer " + token
        }
      })

      this.fetchStudents()
    }
  }
}
</script>