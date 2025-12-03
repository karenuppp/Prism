import { defineStore } from 'pinia';
import { ref } from 'vue';

export const useAppStore = defineStore('app', () => {
  const promptText = ref('');
  const generatedCode = ref('');
  const isGenerating = ref(false);
  const applyVersion = ref(0);

  function triggerApply() {
    applyVersion.value++;
  }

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
    applyVersion,
    triggerApply,
    startGeneration,
    finishGeneration
  };
});