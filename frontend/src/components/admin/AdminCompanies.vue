<template>
  <AdminLayout>

    <h2>Companies</h2>

    <!-- Search -->
    <input 
      v-model="search" 
      placeholder="Search companies..." 
      class="form-control mt-3"
    />

   <!-- 🔴 Pending Companies -->
<h4 class="mt-4">Pending Companies</h4>

<table class="table mt-2">
  <thead>
    <tr>
      <th>Name</th>
      <th>Location</th>
      <th>Action</th>
    </tr>
  </thead>

  <tbody>
    <tr v-for="company in pendingCompanies" :key="company.company_id">
      <td>{{ company.company_name }}</td>
      <td>{{ company.location }}</td>

      <td>
        <button 
          class="btn btn-sm btn-success"
          @click="approve(company)"
        >
          Approve
        </button>
      </td>
    </tr>
  </tbody>
</table>

<p v-if="pendingCompanies.length === 0" class="text-muted">
  No pending companies
</p>

---

<!-- 🟢 Approved Companies -->
<h4 class="mt-5">Approved Companies</h4>

<table class="table mt-2">
  <thead>
    <tr>
      <th>Name</th>
      <th>Location</th>
      <th>Status</th>
      <th>Action</th>
    </tr>
  </thead>

  <tbody>
    <tr v-for="company in approvedCompanies" :key="company.company_id">

      <td>{{ company.company_name }}</td>
      <td>{{ company.location }}</td>

      <td>
        <span 
          class="badge" 
          :class="company.is_active ? 'bg-success' : 'bg-danger'"
        >
          {{ company.is_active ? 'Active' : 'Inactive' }}
        </span>
      </td>

      <td>
        <button 
          class="btn btn-sm btn-warning"
          @click="toggleStatus(company)"
        >
          Toggle
        </button>
      </td>

    </tr>
  </tbody>
</table>

<p v-if="approvedCompanies.length === 0" class="text-muted">
  No approved companies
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
      companies: [],
      search: ""
    }
  },

  computed: {
  filteredCompanies() {
    if (!this.search) return this.companies

    const term = this.search.toLowerCase()

    return this.companies.filter(c =>
      (c.company_name || "").toLowerCase().includes(term) ||
      (c.location || "").toLowerCase().includes(term)
    )
  },

  pendingCompanies() {
    return this.filteredCompanies.filter(c => !c.approved)
  },

  approvedCompanies() {
    return this.filteredCompanies.filter(c => c.approved)
  }
},

  async mounted() {
    this.fetchCompanies()
  },

  methods: {

    async fetchCompanies() {
      const token = localStorage.getItem("token")

      const res = await fetch("http://127.0.0.1:5000/admin/companies", {
        headers: {
          Authorization: "Bearer " + token
        }
      })

      const data = await res.json()
      this.companies = data
    },

    async approve(company) {
      const token = localStorage.getItem("token")

      await fetch(`http://127.0.0.1:5000/admin/approve-company/${company.company_id}`, {
        method: "PUT",
        headers: {
          Authorization: "Bearer " + token
        }
      })

      this.fetchCompanies()
    },

    async toggleStatus(company) {
      const token = localStorage.getItem("token")

      await fetch(`http://127.0.0.1:5000/admin/company/${company.company_id}/toggle`, {
        method: "PUT",
        headers: {
          Authorization: "Bearer " + token
        }
      })

      this.fetchCompanies()
    }

  }
}
</script>