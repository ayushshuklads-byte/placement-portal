<template>
  <div>

    <!-- Navbar -->
    <nav class="navbar navbar-expand-lg bg-dark navbar-dark">
      <div class="container">

        <a class="navbar-brand d-flex align-items-center">
          <!-- <img src="/frontend/src/assets/logo.png" width="40" class="me-2 rounded bg-primary"> -->
          Placement Portal
        </a>

        <div class="ms-auto d-flex gap-2">
          <button class="btn btn-success" @click="$router.push('/login')">
            Login
          </button>

          <div class="dropdown">
            <button class="btn btn-outline-light dropdown-toggle" data-bs-toggle="dropdown">
              Register
            </button>

            <ul class="dropdown-menu">
              <li>
                <button class="dropdown-item" @click="$router.push('/register/student')">
                  Student
                </button>
              </li>
              <li>
                <button class="dropdown-item" @click="$router.push('/register/company')">
                  Company
                </button>
              </li>
            </ul>
          </div>
        </div>

      </div>
    </nav>

    <!-- Hero -->
    <section class="container text-center py-5">
      <h1 class="display-4 text-primary">Welcome to Placement Portal</h1>
      <p class="lead">Connecting Students and Companies</p>

      <div class="mt-4">
        <button class="btn btn-primary btn-lg me-3" @click="$router.push('/login')">
          Get Started
        </button>
      </div>
    </section>

    <!-- Features -->
    <section class="container py-5">
      <div class="row text-center">

        <div class="col-md-4">
          <div class="card p-3 shadow-sm">
            <h4>Students</h4>
            <p>Students can view and apply for jobs.</p>
          </div>
        </div>

        <div class="col-md-4">
          <div class="card p-3 shadow-sm">
            <h4>Companies</h4>
            <p>Companies can post jobs and manage applicants.</p>
          </div>
        </div>

        <div class="col-md-4">
          <div class="card p-3 shadow-sm">
            <h4>Admin</h4>
            <p>Admin manages the system.</p>
          </div>
        </div>

      </div>
    </section>

    <!-- Footer -->
    <footer class="bg-dark text-white text-center p-3">
      Placement Portal | Project
    </footer>

  </div>
</template>