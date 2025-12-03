<script setup lang="ts">
import { ref } from 'vue';
import { Sparkles, Eraser, Wand2, Play, Square } from 'lucide-vue-next';
import { useAppStore } from '../../stores/appStore';


const activeTab = ref<'text' | 'file' | 'image'>('text');
const store = useAppStore();
let abortController: AbortController | null = null;

const handleGenerate = async () => {
  if (!store.promptText.trim()) return;

  if (store.isGenerating) {
    if (abortController) {
      abortController.abort();
      abortController = null;
    }
    store.isGenerating = false;
    return;
  }

  store.startGeneration();
  abortController = new AbortController();

  try {
    const response = await fetch('/generate', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        prompt: store.promptText,
        provider: 'deepseek-r1'
      }),
      signal: abortController.signal
    });

    const data = await response.json();
    if (data.xml_code) {
      store.finishGeneration(data.xml_code);
    }
  } catch (error) {
    console.error('生成失败：', error);
    alert(`生成失败，报错：${error}`);
  } finally {
    store.isGenerating = false;
  }
};

const handleOptimize = async () => {
  if (store.isGenerating) {
    alert('正在生成中，请稍候...');
    return;
  }

  if (!store.generatedCode) {
    alert('先AI或手工绘制一个图表再优化！');
    return;
  }

  if (!store.promptText.trim()) {
    alert('请输入优化需求！');
    return;
  }

  store.startGeneration();
  try {
    const response = await fetch('/generate', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        prompt: store.promptText,
        current_xml: store.generatedCode,
        provider: 'deepseek-r1'
      }),
    });

    const data = await response.json();
    if (data.xml_code) {
      store.finishGeneration(data.xml_code);
    }
  } catch (error) {
    console.error('优化失败：', error);
    alert(`优化失败，报错：${error}`);
  } finally {
    store.isGenerating = false;
  }
};

const handleClear = () => {
  if (store.isGenerating) {
    alert('正在生成中，请稍候...');
    return;
  }
  store.promptText = '';
  store.generatedCode = '';
};

const handleApply = () => {
  if (store.isGenerating) {
    alert('正在生成中，请稍候...');
    return;
  }
  if (!store.generatedCode) {
    alert('没有可应用的代码');
    return;
  }
  store.triggerApply();
};

</script>

<template>
  <aside class="w-80 bg-white border-r border-gray-200 flex flex-col h-full shrink-0">

    <div class="flex border-b border-gray-200">
      <button @click="activeTab = 'text'"
        :class="['flex-1 py-3 text-sm font-medium border-b-2 transition-colors',
          activeTab === 'text' ? 'border-gray-900 text-gray-900' : 'border-transparent text-gray-500 hover:text-gray-700']">
        文本输入
      </button>
      <button @click="activeTab = 'file'"
        :class="['flex-1 py-3 text-sm font-medium border-b-2 transition-colors',
          activeTab === 'file' ? 'border-gray-900 text-gray-900' : 'border-transparent text-gray-500 hover:text-gray-700']">
        文件上传
      </button>
      <button @click="activeTab = 'image'"
        :class="['flex-1 py-3 text-sm font-medium border-b-2 transition-colors',
          activeTab === 'image' ? 'border-gray-900 text-gray-900' : 'border-transparent text-gray-500 hover:text-gray-700']">
        图片上传
      </button>
    </div>

    <div class="flex-1 flex flex-col p-4 overflow-hidden">
      <div class="mb-4">
        <div class="relative">
          <textarea v-model="store.promptText" placeholder="输入你的需求，例如：做一个详细的DeepSeekR1模型框架图..."
            class="w-full h-32 p-3 text-sm border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent resize-none"></textarea>

          <button @click="handleGenerate" class="absolute bottom-3 right-3 group">
            <span v-if="store.isGenerating"
              class="absolute inset-0 rounded-md bg-red-500 opacity-75 animate-ping"></span>
            <div :class="[
              'relative flex items-center justify-center p-1.5 rounded-md transition-all duration-300 shadow-sm',
              store.isGenerating
                ? 'bg-red-600 text-white hover:bg-red-700'
                : 'bg-gray-900 text-white hover:bg-gray-700 hover:scale-105'
            ]">
              <Square v-if="store.isGenerating" class="w-4 h-4 fill-current" />
              <Sparkles v-else class="w-4 h-4" />
            </div>
          </button>
        </div>
      </div>
    </div>

    <div class="flex-1 mb-4 bg-gray-50 rounded-lg border border-gray-200 overflow-auto font-mono text-xs text-gray-600">
      <pre>{{ store.generatedCode }}</pre>
    </div>

    <div class="grid grid-cols-3 gap-2 mb-4">
      <button @click="handleClear"
        class="col-span-1 flex flex-col items-center justify-center p-2 bg-white rounded-lg border border-gray-200 text-gray-600 hover:bg-gray-50 transition-colors">
        <Eraser class="w-4 h-4 mb-1" />
        <span class="text-xs">清除</span>
      </button>
      <button @click="handleOptimize"
        class="col-span-1 flex flex-col items-center justify-center p-2 bg-purple-600 text-white rounded-lg hover:bg-purple-700 transition-colors shadow-sm">
        <Wand2 class="w-4 h-4 mb-1" />
        <span class="text-xs">优化</span>
      </button>
      <button @click="handleApply"
        class="col-span-1 flex flex-col items-center justify-center p-2 bg-gray-900 text-white rounded-lg hover:bg-gray-800 transition-colors shadow-sm">
        <Play class="w-4 h-4 mb-1" />
        <span class="text-xs">应用</span>
      </button>
    </div>

  </aside>
</template>