import { defineStore } from 'pinia';
import { ref } from 'vue';

export const useAppStore = defineStore('app', () => {
  const promptText = ref('');
  const generatedCode = ref('');
  const isGenerating = ref(false);

  function startGeneration() {
    isGenerating.value = true;
  }

  function finishGeneration(code: string) {
    isGenerating.value = false;
    generatedCode.value = code;
  }

  return {
    promptText,
    generatedCode,
    isGenerating,
    startGeneration,
    finishGeneration
  };
});