<script setup lang="ts">
import { ref } from 'vue';
import { Sparkles, Eraser, Wand2, Play } from 'lucide-vue-next';

const activeTab = ref<'text' | 'file' | 'image'>('text');
const promptText = ref('')
const isGenerating = ref(false);
const handleGenerate = async () => {
  if (!promptText.value.trime()) return;

  isGenerating.value = true;
  try {
    const response = await fetch('/generate', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        prompt: promptText.value,
        provider: 'deepseek-r1'
      }),
    });

    const data = await response.json();
    if (data.xml_code) {
      generatedCode.value = data.xml_code;
    }
  } catch (error) {
    console.error('生成失败：', error);
    alert('生成失败，请联系管理员');
  } finally {
    isGenerating.value = false;
  }
};

const generatedCode = ref(`<mxfile>
  <diagram id="mock-diagram">
    <!-- 这里是生成的代码 -->
  </diagram>
</mxfile>`);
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
      >
        文件上传
      </button>
      <button
        @click="activeTab = 'image'"
        :class="['flex-1 py-3 text-sm font-medium border-b-2 transition-colors',
          activeTab === 'image' ? 'border-gray-900 text-gray-900' : 'border-transparent text-gray-500 hover:text-gray-700']"
      >
        图片上传
      </button>
    </div>

    <div class="flex-1 flex flex-col p-4 overflow-hidden">
      <div class="mb-4">
        <div class="relative">
          <textarea
            v-model="promptText"
            placeholder="输入你的需求，例如：做一个详细的DeepSeekR1模型框架图..."
            class="w-full h-32 p-3 text-sm border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent resize-none"
          ></textarea>

          <button 
            @click="handleGenerate"
            :disabled="isGenerating"
            class="absolute bottom-3 right-3 p-1.5 bg-gray-900 text-white rounded-md hover:bg-gray-700 transition-colors">
            <Sparkles class="w-4 h-4" />
          </button>

        </div>
      </div>
    </div>
    <div class="grid grid-cols-3 gap-2 mb-4">
        <button class="col-span-1 flex flex-col items-center justify-center p-2 bg-white rounded-lg border border-gray-200 text-gray-600 hover:bg-gray-50 transition-colors">
          <Eraser class="w-4 h-4 mb-1" />
          <span class="text-xs">清除</span>
        </button>
        <button class="col-span-1 flex flex-col items-center justify-center p-2 bg-purple-600 text-white rounded-lg hover:bg-purple-700 transition-colors shadow-sm">
          <Wand2 class="w-4 h-4 mb-1" />
          <span class="text-xs">优化</span>
        </button>
        <button class="col-span-1 flex flex-col items-center justify-center p-2 bg-gray-900 text-white rounded-lg hover:bg-gray-800 transition-colors shadow-sm">
          <Play class="w-4 h-4 mb-1" />
          <span class="text-xs">应用</span>
        </button>
    </div>
    <div class="flex-1 bg-gray-50 rounded-lg border border-gray-200 p-3 overflow-auto font-mono text-xs text-gray-600">
      <pre>{{ generatedCode }}</pre>
    </div>
  </aside>
</template>