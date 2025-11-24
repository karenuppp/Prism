<script setup lang="ts">
import { History, Lock, Settings, CircleCheck } from 'lucide-vue-next';
</script>

<template>
  <header class="h-14 bg-white border-b border-gray-200 flex items-center justify-between px-4 shrink-0">
    <div class="flex items-center gap-2">
      <h1 class="text-xl font-bold text-gray-800">Prism</h1>
      <span class="text-xs text-gray-500 mt-1">让AI帮你画所有你想画的图</span>
    </div>

    <div class="flex items-center gap-3">
      <div class="flex items-center gap-1.5 px-3 py-1.5 bg-green-50 text-green-700 rounded-md text-xs font-medium border border-green-100">
        <CircleCheck class="w-3.5 h-3.5" />
        <span>API - DeepSeek-R1</span>
      </div>

      <button class="flex items-center gap-1.5 px-3 py-1.5 text-gray-600 hover:bg-gray-100 rounded-md text-sm transition-colors">
        <History class="w-4 h-4" />
        <span>历史记录</span>
      </button>

      <button class="flex items-center gap-1.5 px-3 py-1.5 text-gray-600 hover:bg-gray-100 rounded-md text-sm transition-colors">
        <Lock class="w-4 h-4" />
        <span>访问密码</span>
      </button>

      <button class="flex items-center gap-1.5 px-3 py-1.5 text-gray-900 hover:text-white hover:bg-gray-800 rounded-md text-sm transition-colors">
        <Settings class="w-4 h-4" />
        <span>设置</span>
      </button>
    </div>
  </header>
</template>