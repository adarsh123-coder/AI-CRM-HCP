import { createSlice } from "@reduxjs/toolkit";

const initialFormState = {
  doctor_name: "",
  meeting_time: "",
  meeting_date: "",
  meeting_type: "",
  topics: "",
  summary: "",
  sentiment: "",
  materials_shared: "",
  follow_up: "",
};

const interactionSlice = createSlice({
  name: "interaction",

  initialState: {
    form: initialFormState,
    chatHistory: [],
    isLoading: false,
  },

  reducers: {
    // AI updates the interaction form
    applyFormUpdate(state, action) {
      state.form = {
        ...state.form,
        ...action.payload,
      };
    },

    // Add chat message
    addChatMessage(state, action) {
      state.chatHistory.push(action.payload);
    },

    // Loading state
    setLoading(state, action) {
      state.isLoading = action.payload;
    },

    // Clear form and chat
    resetForm(state) {
      state.form = { ...initialFormState };
      state.chatHistory = [];
      state.isLoading = false;
    },
  },
});

export const {
  applyFormUpdate,
  addChatMessage,
  setLoading,
  resetForm,
} = interactionSlice.actions;

export default interactionSlice.reducer;