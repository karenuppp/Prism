<script setup lang="ts">
import { ref } from 'vue';
import { Sparkles } from 'lucide-vue-next';

const activeTab = ref<'text' | 'file' | 'image'>('text');
const promptText = ref('')
</script>

<template>
  <aside class="w-80 bg-white border-r border-gray-200 flex flex-col h-full shrink-0">
    <div class="flex border-b border-gray-200">
      <button
        @click="activeTab = 'text'"
        :class="['flex-1 py-3 text-sm font-medium border-b-2 transition-colors',
          activeTab === 'text' ? 'border-gray-900 text-gray-900' : 'border-transparent text-gray-500 hover:text-gray-700']"
      >
        文本输入  
      </button>
      <button
        @click="activeTab = 'file'"
        :class="['flex-1 py-3 text-sm font-medium border-b-2 transition-colors',
          activeTab === 'file' ? 'border-gray-900 text-gray-900' : 'border-transparent text-gray-500 hover:text-gray-700']"
        文件上传
      </button>
      <button
        @click="activeTab = 'image'"
        :class="['flex-1 py-3 text-sm font-medium border-b-2 transition-colors',
          activeTab === 'image' ? 'border-gray-900 text-gray-900' : 'border-transparent text-gray-500 hover:text-gray-700']"
        图片上传
      </button>
    </div>

    <div class="flex-1 p-4">
      <p class="text-sm text-gray-500">当前选择：{{ activeTab }}</p>
    </div>

    <div class="flex=1 flex flex-col p-4 overflow-hidden">
      <div class="mb-4">
        <div class="relative">
          <textarea
            v-model="promptText"
            placeholder="输入你的需求，例如：做一个详细的DeepSeekR1模型框架图..."
            class="w-full h-32 p-3 text-sm border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent resize-none"
          ></textarea>

          <button class="absolute bottom-3 right-3 p-1.5 bg-gray-900 text-white rounded-md hove:bg-gray-700 transition-colors">
            <Sparkles class="w-4 h-4 />
          </button>

        </div>
      </div>
    </div>
  </aside>
</template>