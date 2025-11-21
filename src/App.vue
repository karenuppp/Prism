<script setup lang="ts">
import AppHeader from './components/layout/AppHeader.vue';
import Sidebar from './components/layout/Sidebar.vue';
import CanvasArea from './components/layout/CanvasArea.vue';
</script>

<template>
  <div class="h-screen w-screen flex flex-col bg-white overflow-hidden">
    <AppHeader />
    <div class="flex-1 flex overflow-hidden">
      <Sidebar />
      <CanvasArea />
    </div>
  </div>
</template>

<style>
body {
  margin: 0;
  padding: 0;
}
</style>
