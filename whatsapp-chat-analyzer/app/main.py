"""
Main Streamlit Application for WhatsApp Chat Analyzer.
"""

import sys
import io
from pathlib import Path
import plotly.express as px

# Add project root to Python path
ROOT_DIR = Path(__file__).parent.parent
sys.path.append(str(ROOT_DIR))

import streamlit as st
import pandas as pd

from src.parser import WhatsAppParser
from src.analyzer import ChatAnalyzer
from src.config import APP_TITLE, APP_ICON, get_current_time


def main():
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon=APP_ICON,
        layout="wide"
    )
    
    st.title(f"{APP_ICON} {APP_TITLE}")
    st.markdown("### Upload your chat and discover insights")
    st.markdown("---")
    
    # Tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "📤 Upload Chat", 
        "📊 Summary", 
        "☁️ Word Cloud", 
        "😊 Sentiment"
    ])
    
    # Session State to store data
    if 'df' not in st.session_state:
        st.session_state.df = None
        st.session_state.analyzer = None
    
    with tab1:
        uploaded_file = st.file_uploader(
            "Upload WhatsApp Chat Export (.txt)",
            type=["txt"],
            help="WhatsApp → Chat → More → Export Chat → Without Media"
        )
        
        if uploaded_file is not None:
            try:
                with open("temp_chat.txt", "wb") as f:
                    f.write(uploaded_file.getbuffer())
                
                st.success(f"✅ File uploaded at {get_current_time()}")
                
                with st.spinner("Parsing and analyzing chat..."):
                    parser = WhatsAppParser()
                    messages = parser.parse_file("temp_chat.txt")
                    df = parser.to_dataframe(messages)
                    
                    if len(df) > 0:
                        st.session_state.df = df
                        st.session_state.analyzer = ChatAnalyzer(df)
                        st.success(f"✅ {len(df)} messages processed successfully!")
                    else:
                        st.error("No valid messages found.")
                    df = st.session_state.df
                analyzer = st.session_state.analyzer
                
                st.subheader("Chat Overview")
                
                # Message Preview
                st.write("**Recent Messages Preview**")
                preview_df = df[['datetime', 'sender', 'message']].head(10)
                st.dataframe(preview_df, use_container_width=True)

            except Exception as e:
                st.error(f"Error: {str(e)}")
    
    # Only show other tabs if data is loaded
    if st.session_state.df is not None and st.session_state.analyzer is not None:
        df = st.session_state.df
        analyzer = st.session_state.analyzer
        
        with tab2:  # Summary
            if st.session_state.df is None:
                st.info("Please upload a chat file in the Upload Chat tab first.")
            else:
                
                
                # Sub-tabs
                subtab1, subtab2, subtab3, subtab4, subtab5 = st.tabs([
                    "👥 Top Senders", 
                    "🔍 Filters", 
                    "⏱️ Response Time", 
                    "😀 Emojis", 
                    "📤 Export"
                ])
                
                with subtab1:
                    st.subheader("Top Senders")
                    top_senders_df = analyzer.get_top_senders(10)
                    st.dataframe(top_senders_df, use_container_width=True)
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        fig1 = px.bar(top_senders_df, x='sender', y='count', 
                                    title="Messages per Sender")
                        st.plotly_chart(fig1, use_container_width=True)
                    
                    with col2:
                        day_activity = analyzer.get_activity_by_day()
                        fig2 = px.bar(day_activity, x='day_name', y='message_count',
                                    title="Messages by Day of Week")
                        st.plotly_chart(fig2, use_container_width=True)
                    
                    # Monthly activity
                    monthly = analyzer.get_activity_by_month()
                    fig3 = px.bar(monthly, x='month', y='message_count',
                                title="Messages per Month")
                    st.plotly_chart(fig3, use_container_width=True)
                
                with subtab2:
                    st.subheader("Filters")
                    # (Keep the filter code from previous version here)
                    col1, col2 = st.columns(2)
                    with col1:
                        selected_senders = st.multiselect(
                            "Filter by Sender(s)",
                            options=sorted(df['sender'].unique()),
                            default=[]
                        )
                    with col2:
                        if 'date_only' in df.columns:
                            min_date = df['date_only'].min()
                            max_date = df['date_only'].max()
                            date_range = st.date_input(
                                "Date Range",
                                value=(min_date, max_date),
                                min_value=min_date,
                                max_value=max_date
                            )
                    
                    filtered_df = df.copy()
                    if selected_senders:
                        filtered_df = filtered_df[filtered_df['sender'].isin(selected_senders)]
                    if 'date_range' in locals() and len(date_range) == 2:
                        filtered_df = filtered_df[
                            (filtered_df['date_only'] >= pd.to_datetime(date_range[0]).date()) & 
                            (filtered_df['date_only'] <= pd.to_datetime(date_range[1]).date())
                        ]
                    st.write(f"**{len(filtered_df)} messages** shown after filtering")
                
                with subtab3:
                    st.subheader("Response Time Analysis")
                    response_stats = analyzer.analyze_response_times()
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Avg Response Time", f"{response_stats['avg_response_minutes']} min")
                    with col2:
                        st.metric("Median Response", f"{response_stats['median_response_minutes']} min")
                    with col3:
                        st.metric("Message Pairs", response_stats['message_pairs_analyzed'])
                
                with subtab4:
                    st.subheader("Emoji Usage")
                    emoji_stats = analyzer.analyze_emojis()
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric("Total Emojis", emoji_stats['total_emojis'])
                    with col2:
                        st.metric("Emojis/Message", emoji_stats['emoji_per_message'])
                    if emoji_stats['top_emojis']:
                        st.write("**Top Emojis**")
                        for em, count in emoji_stats['top_emojis'].items():
                            st.write(f"{em} × {count}")
                
                with subtab5:
                    st.subheader("Export Data")
                    export_df = analyzer.export_analysis()
                    csv = export_df.to_csv(index=False).encode('utf-8')
                    st.download_button(
                        label="📥 Download Full Analysis as CSV",
                        data=csv,
                        file_name="whatsapp_chat_analysis.csv",
                        mime="text/csv",
                    )


        with tab3:  # Word Cloud
            st.subheader("Word Cloud")
            wc_data = analyzer.generate_wordcloud_data()
            
            if wc_data and wc_data['wordcloud']:
                import matplotlib.pyplot as plt
                
                fig, ax = plt.subplots(figsize=(12, 6))
                ax.imshow(wc_data['wordcloud'], interpolation='bilinear')
                ax.axis('off')
                st.pyplot(fig)
                
                st.subheader("Top Words")
                st.dataframe(wc_data['top_words'].reset_index().rename(
                    columns={'index': 'word', 0: 'frequency'}
                ), use_container_width=True)
            else:
                st.warning("Could not generate word cloud.")
        
        with tab4:  # Sentiment
            st.subheader("Sentiment Analysis")
            summary = analyzer.analyze_sentiment()
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Positive", f"{summary['positive_pct']}%", delta="😊")
            with col2:
                st.metric("Neutral", f"{summary['neutral_pct']}%", delta="😐")
            with col3:
                st.metric("Negative", f"{summary['negative_pct']}%", delta="😠")
            
            # Sentiment by sender
            st.subheader("Sentiment by Sender")
            sentiment_by_sender = (analyzer.df.groupby('sender')['sentiment']
                                 .value_counts(normalize=True)
                                 .unstack())
            st.dataframe(sentiment_by_sender, use_container_width=True)
        

if __name__ == "__main__":
    main()