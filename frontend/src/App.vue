<template>
  <div id="app">
    <h1>🚀 Asset Tracker Dashboard</h1>
    
    <div v-if="loading">Fetching assets from API...</div>

    <table v-else border="1" width="100%">
      <thead>
        <tr>
          <th>Name</th>
          <th>Category</th>
          <th>Value ($)</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="asset in assets" :key="asset.id">
          <td>{{ asset.name }}</td>
          <td>{{ asset.category }}</td>
          <td>{{ asset.value }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  data() {
    return {
      assets: [],
      loading: true
    }
  },
  mounted() {
    // Call the Django API when the component is loaded
    this.fetchAssets();
  },
  methods: {
    async fetchAssets() {
      try {
        // We use the full URL of the Django container
        const response = await axios.get('http://localhost:8000/api/assets/');
        this.assets = response.data;
      } catch (error) {
        console.error("❌ Error fetching assets:", error);
      } finally {
        this.loading = false;
      }
    }
  }
}
</script>

<style>
#app { font-family: sans-serif; padding: 20px; }
table { border-collapse: collapse; margin-top: 20px; }
th, td { padding: 10px; text-align: left; }
</style>