
<template>
  <CompanyLayout>

    <h2>Company Profile</h2>

    <div class="card p-4 mt-4" style="max-width: 500px;">

      <input v-model="form.name" class="form-control mb-3" placeholder="Company Name" />
      <input v-model="form.location" class="form-control mb-3" placeholder="Location" />

      <textarea 
        v-model="form.description" 
        class="form-control mb-3"
        placeholder="Description"
      ></textarea>

      <button class="btn btn-primary" @click="updateProfile">
        Update Profile
      </button>

      <p class="mt-2">{{ message }}</p>

    </div>

  </CompanyLayout>
</template>

<script>
import CompanyLayout from "./CompanyLayout.vue"

export default {
  components: { CompanyLayout },

  data() {
    return {
      form: {
        name: "",
        location: "",
        description: ""
      },
      message: ""
    }
  },

  async mounted() {
    this.fetchProfile()
  },

  methods: {

    async fetchProfile() {
      const token = localStorage.getItem("token")

      const res = await fetch("http://127.0.0.1:5000/company/profile", {
        headers: {
          Authorization: "Bearer " + token
        }
      })

      const data = await res.json()

      this.form = {
        name: data.company_name,
        location: data.location,
        description: data.description
      }
    },

    async updateProfile() {
      const token = localStorage.getItem("token")

      const res = await fetch("http://127.0.0.1:5000/company/profile", {
        method: "PUT",
        headers: {
          "Content-Type": "application/json",
          Authorization: "Bearer " + token
        },
        body: JSON.stringify(this.form)
      })

      const data = await res.json()
      this.message = data.message || data.error
    }

  }
}
</script>