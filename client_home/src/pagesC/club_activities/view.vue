<template>
  <view class="page_diy_view page_club_activities_view" :style="{ paddingTop: vuex_custom_bar_height + 'px' }">
    <tn-nav-bar>社团活动详情</tn-nav-bar>
    <view id="page_diy_view" class="page-from">
      <uni-forms :modelValue="form" v-if="is_view()" labelWidth="70px">
        <template v-if="form['extra']">
          <uni-forms-item class="" v-for="(value, key) in form['extra']" :key="key" :label="key" :name="key">
            <text>{{ value }}</text>
          </uni-forms-item>
        </template>
            <uni-forms-item class="" v-if="$check_field('get','activity_name') || ($check_field('add','activity_name') || $check_field('set','activity_name'))" label="活动名称" name="activity_name">
                      <uni-easyinput type="text" v-model="form['activity_name']" v-if="(form['club_activities_id'] && $check_field('set','activity_name')) || (!form['club_activities_id'] && $check_field('add','activity_name'))" :disabled="disabledObj['activity_name_isDisabled']">
                      </uni-easyinput>
		  <!-- 仅查看 -->
          <text v-else-if="$check_field('get','activity_name')">
            {{ form['activity_name'] }}          </text>
                        </uni-forms-item>
              <uni-forms-item class="" v-if="$check_field('get','activity_type') || ($check_field('add','activity_type') || $check_field('set','activity_type'))" label="活动类型" name="activity_type">
              <view class="filter-item" @click="showFilter('activity_type')" v-if="(form['club_activities_id'] && $check_field('set','activity_type')) || (!form['club_activities_id'] && $check_field('add','activity_type'))">
            {{ filter_text.activity_type || '请选择活动类型' }}
          </view>
          <!-- 仅查看 -->
          <text v-else-if="$check_field('get', 'activity_type')">
            {{ form['activity_type'] }}
          </text>
                </uni-forms-item>
              <uni-forms-item class="" v-if="$check_field('get','cover_image') || ($check_field('add','cover_image') || $check_field('set','cover_image'))" label="封面图片" name="cover_image">
              <!-- 修改权限 -->
          <view class="from-img" v-if="form['cover_image'] && $check_field('set', 'cover_image')">
            <image v-if="disabledObj['cover_image_isDisabled']" :src="$fullImgUrl(form['cover_image'])" />
            <image v-if="!disabledObj['cover_image_isDisabled']" :src="$fullImgUrl(form['cover_image'])" @click="change_img('cover_image')" />
          </view>
          <!-- 添加权限 -->
          <view class="from-img" v-else-if="!form['cover_image'] && ($check_field('add','cover_image') || $check_field('set','cover_image'))">
            <view v-if="disabledObj['cover_image_isDisabled']" class="add-img">
              <text>+</text>
            </view>
            <view v-if="!disabledObj['cover_image_isDisabled']" class="add-img" @click="change_img('cover_image')">
              <text>+</text>
            </view>
          </view>
          <!-- 查询权限 -->
          <view class="from-img" v-else-if="$check_field('get', 'cover_image')">
            <image :src="$fullImgUrl(form['cover_image'])" />
          </view>
                </uni-forms-item>
              <uni-forms-item class="" v-if="$check_field('get','activity_time') || ($check_field('add','activity_time') || $check_field('set','activity_time'))" label="活动时间" name="activity_time">
                      <uni-easyinput type="text" v-model="form['activity_time']" v-if="(form['club_activities_id'] && $check_field('set','activity_time')) || (!form['club_activities_id'] && $check_field('add','activity_time'))" :disabled="disabledObj['activity_time_isDisabled']">
                      </uni-easyinput>
		  <!-- 仅查看 -->
          <text v-else-if="$check_field('get','activity_time')">
            {{ form['activity_time'] }}          </text>
                        </uni-forms-item>
              <uni-forms-item class="" v-if="$check_field('get','activity_location') || ($check_field('add','activity_location') || $check_field('set','activity_location'))" label="活动地点" name="activity_location">
                      <uni-easyinput type="text" v-model="form['activity_location']" v-if="(form['club_activities_id'] && $check_field('set','activity_location')) || (!form['club_activities_id'] && $check_field('add','activity_location'))" :disabled="disabledObj['activity_location_isDisabled']">
                      </uni-easyinput>
		  <!-- 仅查看 -->
          <text v-else-if="$check_field('get','activity_location')">
            {{ form['activity_location'] }}          </text>
                        </uni-forms-item>
              <uni-forms-item class="" v-if="$check_field('get','event_spots') || ($check_field('add','event_spots') || $check_field('set','event_spots'))" label="活动名额" name="event_spots">
                      <uni-easyinput type="text" v-model="form['event_spots']" v-if="(form['club_activities_id'] && $check_field('set','event_spots')) || (!form['club_activities_id'] && $check_field('add','event_spots'))" :disabled="disabledObj['event_spots_isDisabled']">
                      </uni-easyinput>
		  <!-- 仅查看 -->
          <text v-else-if="$check_field('get','event_spots')">
            {{ form['event_spots'] }}          </text>
                        </uni-forms-item>
              <uni-forms-item class="" v-if="$check_field('get','community_users') || ($check_field('add','community_users') || $check_field('set','community_users'))" label="社团用户" name="community_users">
              <uni-data-select
              id="form_community_users"
              v-model="form['community_users']"
              :localdata="list_user_community_users"
              :clear="!disabledObj['community_users_isDisabled']"
              :disabled="disabledObj['community_users_isDisabled']"
              v-if="(form['club_activities_id'] && $check_field('set', 'community_users')) || (!form['club_activities_id'] && $check_field('add', 'community_users'))"
			   style="width: 100%;"
          ></uni-data-select>
          <uni-data-select
              v-model="form['community_users']"
              :localdata="list_user_community_users"
              :clear="false"
              :disabled="true"
              v-else-if="$check_field('get', 'community_users')"
              id="community_users"
			  style="width: 100%;"
          ></uni-data-select>
                </uni-forms-item>
              <uni-forms-item class="" v-if="$check_field('get','community_name') || ($check_field('add','community_name') || $check_field('set','community_name'))" label="社团名称" name="community_name">
                      <uni-easyinput type="text" v-model="form['community_name']" v-if="(form['club_activities_id'] && $check_field('set','community_name')) || (!form['club_activities_id'] && $check_field('add','community_name'))" :disabled="disabledObj['community_name_isDisabled']">
                      </uni-easyinput>
		  <!-- 仅查看 -->
          <text v-else-if="$check_field('get','community_name')">
            {{ form['community_name'] }}          </text>
                        </uni-forms-item>
              <uni-forms-item class="editor-item" v-if="$check_field('get','activity_specificss') || ($check_field('add','activity_specificss') || $check_field('set','activity_specificss'))" label="活动详情" name="activity_specificss">
              <sp-editor
            v-if="(form['club_activities_id'] && $check_field('set', 'activity_specificss')) || (!form['club_activities_id'] && $check_field('add', 'activity_specificss'))"
            :toolbar-config="{
              excludeKeys: ['direction', 'date', 'lineHeight', 'letterSpacing', 'listCheck','export','video'],
              iconSize: '18px'
            }"
            @init="initEditor_activity_specificss"
            @input="inputOver_activity_specificss"
            @upinImage="upinImage_activity_specificss"
          ></sp-editor>
          <text v-else-if="$check_field('get', 'activity_specificss')" v-html="form['activity_specificss']">
          </text>
                </uni-forms-item>
          <uni-forms-item label="审核状态" name="examine_state">
          <uni-data-select
              v-model="form['examine_state']"
              :localdata="list_examine_state"
              v-if="(form['examine_state'] && $check_examine()) || (!form['examine_state'] && $check_examine())"
			  style="width: 100%;"
          ></uni-data-select>
          <text v-else>{{form["examine_state"]}}</text>
        </uni-forms-item>
        <uni-forms-item label="计时器标题" name="timer_title">
            <uni-easyinput v-if="(form['club_activities_id'] && $check_action('/club_activities/view','set')) || (!form['club_activities_id'] && $check_action('/club_activities/view','add'))" v-model="form['timer_title']" type="text" :disabled="disabledObj['timer_title_isDisabled']" />
            <text v-else-if="$check_field('get','timer_title')">
              {{ form['timer_title'] }}
            </text>
        </uni-forms-item>
        <uni-forms-item label="计时开始时间" name="timing_start_time">
            <uni-datetime-picker v-if="(form['club_activities_id'] && $check_action('/club_activities/view','set')) || (!form['club_activities_id'] && $check_action('/club_activities/view','add'))" @change="changeLog($event,'timing_start_time')" v-model="form['timing_start_time']" type="datetime" :disabled="disabledObj['timing_start_time_isDisabled']" />
            <text v-else-if="$check_field('get','timing_start_time')">
              {{ form['timing_start_time'] }}
            </text>
        </uni-forms-item>
        <uni-forms-item label="计时结束时间" name="timing_end_time">
            <uni-datetime-picker v-if="(form['club_activities_id'] && $check_action('/club_activities/view','set')) || (!form['club_activities_id'] && $check_action('/club_activities/view','add'))" @change="changeLog($event,'timing_end_time')" v-model="form['timing_end_time']" type="datetime" :disabled="disabledObj['timing_end_time_isDisabled']" />
            <text v-else-if="$check_field('get','timing_end_time')">
              {{ form['timing_end_time'] }}
            </text>
        </uni-forms-item>
      </uni-forms>
      <view class="form-footer" v-if="$check_action('/club_activities/view','set') || ($check_action('/club_activities/view','add') || $check_option('/club_activities/table','examine'))">
        <view class="me-btn btn-submit" @click="submit_()"> 提交 </view>
        <view class="me-btn btn-cancel" @click="cancel()">取消</view>
      </view>
      <view class="form_button" v-else>
        <view class="me-btn btn-cancel" @click="cancel()">返回</view>
      </view>
    </view>
                <!--分类选择器-->
        <uni-popup ref="filterPopup" type="bottom" background-color="#fff">
          <view class="filter-popup">
            <view class="popup-header">
              <text class="popup-title">{{ popupTitle }}</text>
              <text class="popup-close" @click="hideFilter">取消</text>
            </view>
            <picker-view class="cascader-picker" :value="cascaderIndex" @change="cascaderPickerChange" :key="cascaderColumns.length" 
              indicator-style="height: 50px;">
              <picker-view-column v-for="(column, colIndex) in cascaderColumns" :key="colIndex">
                <view class="picker-item" :class="{ active: cascaderIndex[colIndex] === 0 }">全部</view>
                <view v-for="(item, index) in column" :key="index" class="picker-item"
                  :class="{ active: cascaderIndex[colIndex] === index + 1 }">
                                                                                                                                                                                                                                                                                                                                                                                                                                                  {{ item.activity_type }}
                                  </view>
              </picker-view-column>
            </picker-view>

            <view class="popup-footer">
              <button class="confirm-btn" @click="confirmFilter">确定</button>
            </view>
          </view>
        </uni-popup>
                                          </view>
</template>

<script>
import mixin from '@/libs/mixins/page.js';
                                    
									import { uploadFilePathApi, uploadFileApi } from '@/api/common.js';
export default {
  mixins: [mixin],
  components: {
  									  },
  data() {
    return {
	  today: new Date().toISOString().split('T')[0],
      field: "club_activities_id",
      url_add: "~/api/club_activities/add?",
      url_set: "~/api/club_activities/set?",
      url_get_obj: "~/api/club_activities/get_obj?",
      url_upload: "~/api/club_activities/upload?",
      activity_name: null,
	      activity_type: null,
	      cover_image: null,
	      activity_time: null,
	      activity_location: null,
	      event_spots: null,
	      community_users: null,
	      community_name: null,
	      activity_specificss: null,
										                                        editorIns_activity_specificss: null,
        query: {
        "club_activities_id": 0,
      },
      oldForm: {},
      form: {
          "activity_name":  '', // 活动名称
            "activity_type":  '', // 活动类型
            "cover_image":  '', // 封面图片
            "activity_time":  '', // 活动时间
            "activity_location":  '', // 活动地点
            "event_spots":  0 , // 活动名额
            "community_users": 0, // 社团用户
            "community_name":  '', // 社团名称
            "activity_specificss":  '', // 活动详情
          "examine_state": "未审核",
        "club_activities_id": 0, // ID
        "timer_title":'', // 计时器标题
        "timing_start_time":'', // 计时开始时间
        "timing_end_time":'', // 计时结束时间
        "create_by": 0, // 创建人
      },
      disabledObj:{
          "activity_name_isDisabled": false,
            "activity_type_isDisabled": false,
            "cover_image_isDisabled": false,
            "activity_time_isDisabled": false,
            "activity_location_isDisabled": false,
                "community_users_isDisabled": false,
            "community_name_isDisabled": false,
            "activity_specificss_isDisabled": false,
          "timer_title_isDisabled": false, // 计时器标题
        "timing_start_time_isDisabled": false, // 计时开始时间
        "timing_end_time_isDisabled": false, // 计时结束时间
      },
                          // 活动类型选项列表
      list_activity_type: [],
                                                      // 用户列表
      list_user_community_users: [],
                  // 用户组
      group_user_community_users: "",
                                  list_examine_state:[{value:"未审核",text:"未审核"},{value:"已通过",text:"已通过"},{value:"未通过",text:"未通过"}],
									      uploadKey: '',
      uploadOptions: {
        url: this.$fullImgUrl('~/api/club_activities/upload')
      },
      currentFilterType: '', // 当前筛选类型
      popupTitle: '',
      // 选择器数据
      cascaderList: [],
      cascaderColumns: [[], [], []],
      cascaderIndex: [0, 0, 0],
      // 显示文本
      filter_text: {
  	  			    activity_type: '',
	  	  	  	  	  	  	  	        },
      fieldCallbacks: {
  	  	  	  	  	  	  	  	  	        },
									    };
  },
  computed: {
    aiForm() {
      let form = {
                                                                                                                                          };
      return form;
    },
									    									  },
  methods: {
									        	        	        	        	        	        	        	        	        	        					submit_after(json, func) {
            let currentPath = '';
            // #ifdef H5
            currentPath = this.$route.fullPath;
            // #endif
                
            // #ifndef H5
            const pages = getCurrentPages();
            const currentPage = pages[pages.length - 1];
            currentPath = currentPage.route || currentPage.$page.fullPath;
            // #endif
            let skip_Path = currentPath.replace('/view', '/table')
            const navigate = () => {
				      // #ifdef H5
				      this.$router.push(skip_Path);
				      // #endif
				      // #ifndef H5
				      uni.navigateTo({
				          url: skip_Path
				      });
				      // #endif
				    }
                  let message_inform = {
          title: '审核结果',
          type: '通知',
          content: "你在社团活动下提交的内容，审核结果为：" + this.form.examine_state,
          state: 1,
          user_id: this.form.create_by
        }
        this.$post("~/api/message_inform/add", message_inform)
          						if(!this.form.club_activities_id){
    				                      		                      		                      		        							                                        		                      		        							                                        		                      		        							                                        		        							                                        		                                  							setTimeout(navigate, 800);
						}else{
							navigate();
						}
					},
    /**
     * 提交前验证事件
     * @param {Object} 请求参数
     * @return {String} 验证成功返回null, 失败返回错误提示
     */
    async submit_check(param) {
                                                                                                                                                                                          return null;
    },
    changeLog(v, value) {
      this.form[value] = v;
    },
    handleUploadClick(key,index) {
      this.uploadKey = key;
      if(key == 'checkForm'){
        this.$refs['XeUpload'+index][0].upload('file', {});
      }else {
        this.$refs.XeUpload.upload('file', {});
      }
    },
    handleUploadCallback(e) {
      if (e.type == 'success') {
        try {
          if (this.uploadKey == 'checkForm') {
            this.checkForm.file = [{
              name: e.data[0].response.result.url.split('/upload/')[1],
              url: e.data[0].response.result.url,
            }];
          } else {
            this[this.uploadKey] = e.data[0].response.result.url;
          }
          uni.showToast({ title: '上传成功',icon: 'success',duration: 2000 });

        } catch (error) {
          uni.showToast({ title: '处理上传数据失败',icon: 'none',duration: 3000 });
        }
      } else {
        console.log('上传失败: ', e);
      }
    },
    uploadFile_(type, fileType) {
      if (fileType === 'video') {
        uni.chooseVideo({
          sourceType: ['album', 'camera'],
          success: (res) => {
            this.successChoose(res.tempFilePath, type);
          },
          fail: (err) => {
            console.error('选择视频失败:', err);
            uni.showToast({
              title: '选择视频失败',
              icon: 'none'
            });
          }
        });
        return;
      }
      if (fileType === 'audio') {
        // #ifdef H5
        const input = document.createElement('input');
        input.type = 'file';
        input.style.display = 'none';
        input.accept = 'audio/*';
        input.onchange = (e) => {
          if (e.target.files[0]) {
            const url = URL.createObjectURL(e.target.files[0]);
            this.successChoose(url, type);
            input.remove();
          }
        };
        document.body.appendChild(input);
        input.click();
        return;
        // #endif
        // #ifdef APP-PLUS
        plus.gallery.pick((e) => {
          this.successChoose(e.files[0], type);
        }, null, { filter: 'none', multiple: false });
        return;
        // #endif
        // #ifdef MP-WEIXIN
        wx.chooseMessageFile({
          count: 1,
          success: (res) => {
            this.successChoose(res.tempFiles[0].path, type);
          }
        });
        return;
        // #endif
      }
    },
    successChoose(filePath, type) {
      uni.uploadFile({
        url: this.$fullUrl('~/api/club_activities/upload?'),
        filePath,
        name: 'file',
        success: (uploadFileRes) => {
          if (uploadFileRes.data.error) {
            uni.showToast({ title: uploadFileRes.data.error.message, icon: 'none' });
          } else {
            this[type] = JSON.parse(uploadFileRes.data).result.url;
          }
        },
      });
    },
                      close_(type) {
      if (type == 'activity_name') this['activity_name'] = this.form['activity_name'] = "";
      if (type == 'activity_type') this['activity_type'] = this.form['activity_type'] = "";
      if (type == 'cover_image') this['cover_image'] = this.form['cover_image'] = "";
      if (type == 'activity_time') this['activity_time'] = this.form['activity_time'] = "";
      if (type == 'activity_location') this['activity_location'] = this.form['activity_location'] = "";
      if (type == 'event_spots') this['event_spots'] = this.form['event_spots'] = "";
      if (type == 'community_users') this['community_users'] = this.form['community_users'] = "";
      if (type == 'community_name') this['community_name'] = this.form['community_name'] = "";
      if (type == 'activity_specificss') this['activity_specificss'] = this.form['activity_specificss'] = "";
    },
    submit_() {
        if (this['activity_name'] !== null) this.form['activity_name'] = this['activity_name']
          if (this['activity_type'] !== null) this.form['activity_type'] = this['activity_type']
          if (this['cover_image'] !== null) this.form['cover_image'] = this['cover_image']
          if (this['activity_time'] !== null) this.form['activity_time'] = this['activity_time']
          if (this['activity_location'] !== null) this.form['activity_location'] = this['activity_location']
          if (this['event_spots'] !== null) this.form['event_spots'] = this['event_spots']
          if (this['community_users'] !== null) this.form['community_users'] = this['community_users']
          if (this['community_name'] !== null) this.form['community_name'] = this['community_name']
          if (this['activity_specificss'] !== null) this.form['activity_specificss'] = this['activity_specificss']
        if(this.form.extra !== null) this.form.extra = JSON.stringify(this.form.extra)

      console.log(this.form)
      if(!this.form.club_activities_id){
				this.form.create_by = this.user.user_id;
			}
      this.submit();
    },
    /**
     * 上传文件
     * @param {Object} param文件参数
     */
    change_file(key_name) {
      var _self = this;
      // 选择图像方法
      uni.chooseFile({
        count: 1,
        sizeType: ['original', 'compressed'], //可以指定是原图还是压缩图，默认二者都有
        sourceType: ['album'], //从相册选择
        success: (file) => {
          const tempFilePaths = file.tempFilePaths;
          const filePath = tempFilePaths[0];
          uploadFilePathApi(
            '/club_activities/upload',
            filePath,
            undefined,
            {
              i_want_to_customize: 'test',
            },
            (task) => {
              task.onProgressUpdate((res) => {
                this.percent = res.progress;
                console.log('上传进度' + res.progress);
                console.log('已经上传的数据长度' + res.totalBytesSent);
                console.log('预期需要上传的数据总长度' + res.totalBytesExpectedToSend);
              });
            }
          ).then((res) => {
            const filename = res.result.url;
            this.form[key_name] = filename;
          });
        },
        error: function (e) {
          console.log(e);
        },
      });
    },
    /**
     * 上传图片
     * @param {Object} param文件参数
     */
    change_img(key_name) {
      var _self = this;
      _self.upload_img_flag = false;
      // 选择图像方法
      uni.chooseImage({
        count: 1,
        sizeType: ['original', 'compressed'], //可以指定是原图还是压缩图，默认二者都有
        // sourceType: ['album'], //从相册选择
        success: (file) => {
          const tempFilePaths = file.tempFilePaths;
          const filePath = tempFilePaths[0];
          uploadFilePathApi('/club_activities/upload',filePath,undefined,undefined,
            (task) => {
              task.onProgressUpdate((res) => {
                this.percent = res.progress;
                console.log('上传进度' + res.progress);
                console.log('已经上传的数据长度' + res.totalBytesSent);
                console.log('预期需要上传的数据总长度' + res.totalBytesExpectedToSend);
              });
            }
          ).then((res) => {
            const filename = res.result.url;
            this.form[key_name] = filename;
          });
        },
        error: function (e) {
          console.log(e);
        },
      });
    },
    /**
     * 获取对象后获取缓存表单
     * @param {Object} json
     * @param {Object} func
     */
    get_obj_before(param) {
      var form = uni.db.get('form');
      if (form) {
        delete form.examine_state;
        delete form.examine_reply;
        this.obj = uni.push(this.obj, form);
        this.form = uni.push(this.form, form);
      }
      var arr = [];
      for (let key in form) {
        arr.push(key);
      }
      for (var i = 0; i < arr.length; i++) {
        this.disabledObj[arr[i] + '_isDisabled'] = true;
		if(arr[i] === "source_table"){
			this.form['source_table'] = form[arr[i]]
		}
		if(arr[i] === "source_id"){
			this.form['source_id'] = form[arr[i]]
		}
		if(arr[i] === "source_user_id"){
			this.form['source_user_id'] = form[arr[i]]
		}
      }
          if (this['activity_name'] !== null) this.form['activity_name'] = this['activity_name']
              if (this['activity_type'] !== null) this.form['activity_type'] = this['activity_type']
              if (this['cover_image'] !== null) this.form['cover_image'] = this['cover_image']
              if (this['activity_time'] !== null) this.form['activity_time'] = this['activity_time']
              if (this['activity_location'] !== null) this.form['activity_location'] = this['activity_location']
              if (this['event_spots'] !== null) this.form['event_spots'] = this['event_spots']
              if (this['community_users'] !== null) this.form['community_users'] = this['community_users']
              if (this['community_name'] !== null) this.form['community_name'] = this['community_name']
              if (this['activity_specificss'] !== null) this.form['activity_specificss'] = this['activity_specificss']
          uni.db.del('form');

      return param;
    },
        
        /**
     * 获取活动类型列表
     */
    async get_list_activity_type() {
              let param = {}
                                                                                                                                                                                                  var json = await this.$get("~/api/activity_type/get_list",param);
      if(json.result && json.result.list){
        if (json.result.list.length > 0 && 'type' in json.result.list[0]) {
          json.result.list = json.result.list.filter(item => item.type == 1);
        }
              const hasFatherId = json.result.list.some(item => 'father_id' in item);
        if (hasFatherId) {
          this.list_activity_type = this.buildTree(json.result.list, 0, 'activity_type_id');
        }else{
          this.list_activity_type = json.result.list.map(item => ({
            activity_type: item.activity_type,
            children: []
          }));
        }
        if(!this.form["club_activities_id"]) {
                      this.form["activity_type"] = this.list_activity_type[0].activity_type;
                    this.filter_text.activity_type = this.list_activity_type[0].activity_type;
          this.callFieldCallback('activity_type', this.list_activity_type[0].activity_type);
        }
            }
      else if(json.error){
        console.error(json.error);
      }
        },
          buildTree(list, fatherId, type) {
        const tree = [];
        for (let item of list) {
          if (item.father_id === fatherId) {
            const children = this.buildTree(list, item[type], type);
            item.children = children.length > 0 ? children : [];
            tree.push(item);
          }
        }
        return tree;
      },
                    
          
          
          
          
          /**
     * 获取社团用户用户列表
     */
    async get_list_user_community_users() {
      var json = await this.$get("~/api/user/get_list?user_group=社团用户");
      if(json.result && json.result.list){
        json.result.list.map((o) => this.list_user_community_users.push({value:o.user_id,text:o.nickname + '-' + o.username}));
      }
      else if(json.error){
        console.error(json.error);
      }
    },
        /**
     * 获取社团用户用户组
     */
    async get_group_user_community_users() {
      this.form["community_users"] = this.user.user_id;
      var json = await this.$get("~/api/user_group/get_obj?name=社团用户");
      if(json.result && json.result.obj){
        this.group_user_community_users = json.result.obj;
        this.get_user_session_community_users(this.form['community_users'])
      }
      else if(json.error){
        console.error(json.error);
      }
    },
    get_user_session_community_users(id){
      var _this = this;
      var user_id = {"user_id":_this.user.user_id}
      var url = "~/api/"+_this.group_user_community_users.source_table+"/get_obj"
      this.$get(url, user_id, function(res) {
        if (res.result && res.result.obj) {
          var arr = []
          for (let key in res.result.obj) {
            arr.push(key)
          }
          var arrForm = []
          for (let key in _this.form) {
            arrForm.push(key)
          }
          if(_this.user.user_group == '社团用户'){
            _this.form["community_users"] = _this.user.user_id
          }
          _this.disabledObj['community_users' + '_isDisabled'] = true
          for (var i=0;i<arr.length;i++){
            if (arr[i]!=='examine_state' && arr[i]!=='examine_reply') {
              for (var j = 0; j < arrForm.length; j++) {
                if (arr[i] === arrForm[j]) {
                  if (arr[i] !== "community_users" && arr[i] !== "create_by") {
                    _this.form[arrForm[j]] = res.result.obj[arr[i]]
                    _this.disabledObj[arrForm[j] + '_isDisabled'] = true
                    break;
                  } else {
                    _this.disabledObj[arrForm[j] + '_isDisabled'] = true
                  }
                }
              }
            }
          }
        }
      });
    },
          
          
          
      // 显示筛选弹窗
    showFilter(type) {
      this.currentFilterType = type;
      switch (type) {
	        	                case 'activity_type':
          this.popupTitle = '选择活动类型';
          this.initCascader(this.list_activity_type);
          break;
        	        	        	        	        	        	        	        	      }
      this.$refs.filterPopup.open();
    },
	initCascader(list) {
		this.cascaderList = list;
		const maxDepth = Math.max(1, this.getMaxDepth(list));
		this.cascaderColumns = Array(maxDepth).fill().map(() => []);
		this.cascaderIndex = Array(maxDepth).fill(0);
		this.cascaderColumns[0] = list;
		// 递归设置后续列数据
		this.updateCascaderColumns(0);
	},
	// 计算最大深度
	getMaxDepth(list, depth = 1) {
		if (!list || list.length === 0) return depth;
		let max = depth;
		for (let item of list) {
			if (item.children && item.children.length > 0) {
				const childDepth = this.getMaxDepth(item.children, depth + 1);
				max = Math.max(max, childDepth);
			}
		}
		return max;
	},
	// 更新级联列数据
	updateCascaderColumns(level) {
		// 更新当前层级的下一个层级
		const nextLevel = level + 1;
		if (nextLevel >= this.cascaderColumns.length) return;
		
		const currentList = this.cascaderColumns[level];
		const currentIndex = this.cascaderIndex[level];

		if (currentIndex > 0 && currentList[currentIndex - 1]?.children) {
			this.cascaderColumns[nextLevel] = currentList[currentIndex - 1].children;
		} else {
			this.cascaderColumns[nextLevel] = [];
		}
		this.$forceUpdate();
			// 递归更新后续层级
		this.updateCascaderColumns(nextLevel);
	},
	// 选择器变化
	cascaderPickerChange(e) {
		const value = e.detail.value;
		// 找出变化的层级
		let changedLevel = 0;
		for (let i = 0; i < value.length; i++) {
			if (value[i] !== this.cascaderIndex[i]) {
				changedLevel = i;
				break;
			}
		}
		// 更新索引
		this.cascaderIndex = value;
		this.updateCascaderColumns(changedLevel);

		// 重置后续级别的索引为0
		for (let i = changedLevel + 1; i < this.cascaderIndex.length; i++) {
			this.cascaderIndex[i] = 0;
		}
	},
	// 确认选择
	confirmFilter() {
		let selectedText = '';
		let queryValue = '';

		const selected = [];
    let fieldValue = '';
		for (let i = 0; i < this.cascaderColumns.length; i++) {
			if (this.cascaderIndex[i] > 0) {
				const item = this.cascaderColumns[i][this.cascaderIndex[i] - 1];
				selected.push(item);
			}
		}

		if (selected.length > 0) {
			const lastItem = selected[selected.length - 1];
																																																																									              selectedText = selected.map(item => item.activity_type).join(' / ');
                fieldValue = lastItem.activity_type;
          }else{
			selectedText = '';
      fieldValue = '';
		}


		// 更新显示文本和查询条件
		this.filter_text[this.currentFilterType] = selectedText;
    this.form[this.currentFilterType] = fieldValue;

    this.callFieldCallback(this.currentFilterType, fieldValue);
  		this.hideFilter();
	},
	hideFilter() {
		this.$refs.filterPopup.close();
	},
  callFieldCallback(fieldType, value) {
    const callbackName = this.fieldCallbacks[fieldType];
    if (callbackName && typeof this[callbackName] === 'function') {
      this[callbackName](value);
    }
  },
      /**
     * 获取对象之后
     * @param {Object} json
     * @param {Object} func
     */
    async get_obj_after(json, func) {
      if (json.result.obj.extra) {
        this.form.extra = JSON.parse(json.result.obj.extra);
      }
                                                  if (json.result.obj.activity_type) {
        this.filter_text.activity_type = json.result.obj.activity_type;
      }
                                                                                                                                                                                
      if (json.result.obj.create_by) {
        this.form.create_by = json.result.obj.create_by;
            }
      this.oldForm = JSON.parse(JSON.stringify(this.form));
    },

    is_view() {
      var bl = this.user_group == '管理员';

      if (!bl) {
        bl = this.$check_action('/club_activities/table', 'add');
        console.log(bl ? '你有表格添加权限视作有添加权限' : '你没有表格添加权限');
      }
      if (!bl) {
        bl = this.$check_action('/club_activities/table', 'set');
        console.log(bl ? '你有表格添加权限视作有修改权限' : '你没有表格修改权限');
      }
      if (!bl) {
        bl = this.$check_action('/club_activities/view', 'add');
        console.log(bl ? '你有视图添加权限视作有添加权限' : '你没有视图添加权限');
      }
      if (!bl) {
        bl = this.$check_action('/club_activities/view', 'set');
        console.log(bl ? '你有视图修改权限视作有修改权限' : '你没有视图修改权限');
      }
      if (!bl) {
        bl = this.$check_action('/club_activities/view', 'get');
        console.log(bl ? '你有视图查询权限视作有查询权限' : '你没有视图查询权限');
      }

      console.log(
        bl
          ? '具有当前页面的查看权，请注意这不代表你有字段的查看权'
          : '无权查看当前页，请注意即便有字段查询权限没有页面查询权限也不行'
      );

      return bl;
    },
                                    inputOver_activity_specificss(e) {
    this.form['activity_specificss'] = e.html
  },
  initEditor_activity_specificss(editor) {
    this.editorIns_activity_specificss = editor // 保存编辑器实例
    // 保存编辑器实例后，可以在此处获取后端数据，并赋值给编辑器初始化内容
    this.preRender_activity_specificss()
  },
  preRender_activity_specificss() {
    setTimeout(() => {
      // 异步获取后端数据后，初始化编辑器内容
      this.editorIns_activity_specificss.setContents({
        html: this.form['activity_specificss']
      })
    }, 1000)
  },
  async upinImage_activity_specificss(tempFiles, editorCtx) {
    uni.showLoading({
      title: '上传中请稍后',
      mask: true
    })

    // 获取文件路径
    const filePath = tempFiles[0].path || tempFiles[0].tempFilePath;
    uni.uploadFile({
      url: this.$fullUrl('~/api/club_activities/upload'),
      filePath: filePath,
      name: 'file', // 后端接收的字段名
      success: (uploadRes) => {
        uni.hideLoading();
        try {
          const res = JSON.parse(uploadRes.data);
          
          // 上传成功后插入图片到编辑器
          if (res && res.result && res.result.url) {
            editorCtx.insertImage({
              src: this.$fullImgUrl(res.result.url),
              width: '80%',
              success: function () {
                console.log('图片插入成功');
              }
            });
          }
        } catch (error) {
          console.error('解析上传结果失败:', error);
          uni.showToast({
            title: '上传失败',
            icon: 'error'
          });
        }
      },
      fail: (error) => {
        console.error('上传失败:', error);
        uni.hideLoading();
        uni.showToast({
          title: '上传失败',
          icon: 'error'
        });
      }
    });
  },
      },
  created() {
          this.get_list_activity_type();
                            this.get_list_user_community_users();
              this.get_group_user_community_users();
                  },
};
</script>

<style lang="scss" scoped>
  @import 'styles/pagesC/index.scss';
  .detailed_address {
    width: 100%;
    background-color: #f7f6f6;
    border: 1px solid #eaeaea;
    border-radius: 5px;
    padding: 8px;
    min-height: 35px;
  }
  .check-item-list {
    width: 100%;
  }

  .check-item-list .check-item-li .check-item {
    width: 100%;
    height: 70px;
    display: flex;
    flex-direction: row;
    align-items: center;
    padding: 0 10px;
    box-sizing: border-box;
    background-color: #fff;
    line-height: 100%;
    position: relative;
    margin: 10px 0;
    border: 1px solid #000;
  }

  .check-item-list .check-item-li .check-item .image-container {
    display: block;
    width: 50px;
    height: 50px;
  }

  .check-item-list .check-item-li .check-item .check-item-title {
    width: 60%;
    margin-left: 10px;
  }

  .check-item-list .check-item-li .check-item .check-item-title>p:nth-child(1) {
    font-weight: bold;
    margin-bottom: 10px;
    text-align: left;
    font-size: 16px;
  }

  .check-item-list .check-item-li .check-item .check-item-title>p:nth-child(2) {
    width: 100%;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
  }

  .check-item-list .check-item-li .check-item .check-item-btn {
    margin-left: auto;
    display: flex;
    flex-direction: row;
    align-items: center;
  }

  .check-item-list .check-item-li .check-item-form {
    width: 100%;
    background-color: #fff;
    margin-top: 10px;
    padding: 10px 0;
    box-sizing: border-box;
  }

  .check-item-list .check-item-li .check-item-form form {
    margin: 0 auto !important;
  }

  .check-item-list .check-item-li .check-item-form form .el-form-item {
    margin-bottom: 15px;
  }

  .check-item-list .check-item-li .check-item-complete {
    border: 1px solid #409eff;
    overflow: hidden;
  }

  .check-item-list .check-item-li .check-item-complete:before {
    content: '';
    position: absolute;
    right: 0;
    top: 0;
    border: 15px solid #409eff;
    border-bottom-color: transparent;
    border-left-color: transparent;
  }

  .check-item-list .check-item-li .check-item-complete:after {
    content: '';
    width: 8px;
    height: 4px;
    position: absolute;
    right: 3px;
    top: 3px;
    border: 2px solid #fff;
    border-bottom-color: transparent;
    border-left-color: transparent;
    transform: rotate(135deg);
  }

  .ccc {
    color: #ccc;
  }

  .ql-container {
    border: 1px solid #d9d9d9;
    border-radius: 4px;
  }

  .face-content {
    height: 460rpx !important;
    width: 500rpx;
    background-color: transparent !important;
  }

  .face-content .face-img {
    width: 100%;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }

  .face-content .face-img .img-wrap {
    width: 100%;
    height: 100%;
  }

  .face-content .face-img .add-img {
    flex: 1;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 32px;
  }

  .face-content button {
    font-size: 14rpx;
    margin-top: 5rpx;
  }

  .account_login .face-content {
    background-color: #ffffff;
  }

  .face-content .face-camera {
    width: 100%;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }

  // 编辑器样式
  .editor-item ::v-deep .uni-forms-item__content {
    border: 1px solid #e4e4e4;
  }
.filter-item {
  border: 1px solid #e5e5e5;
  color: #6a6a6a;
  text-align: center;
  margin-bottom: 10px;
  width: 100%;
  height: 36px;
  line-height: 36px;
  border-radius: 4px;
}

.filter-popup {
	background: #fff;
	border-radius: 16px 16px 0 0;
	height: 60vh;
	display: flex;
	flex-direction: column;
}

.popup-header {
	display: flex;
	justify-content: space-between;
	align-items: center;
	padding: 16px 20px;
	border-bottom: 1px solid #f0f0f0;
}

.popup-title {
	font-size: 18px;
	font-weight: 600;
	color: #333;
}

.popup-close {
	font-size: 16px;
	color: #666;
}

.single-picker,
.cascader-picker {
	flex: 1;
	height: 300px;
}

.picker-item {
	display: flex;
	align-items: center;
	justify-content: center;
	height: 50px;
	font-size: 16px;
	color: #666;
}

.picker-item.active {
	color: #0079fe;
	font-weight: 600;
}

.popup-footer {
	padding: 16px 20px;
	border-top: 1px solid #f0f0f0;
}

.confirm-btn {
	width: 100%;
	background: #0079fe;
	color: #fff;
	border: none;
	border-radius: 8px;
	padding: 12px;
	font-size: 16px;
}
.related-notes-list {
  display: flex;
  flex-wrap: wrap;
  width: 100%;
  box-sizing: border-box;
}

.related-notes-item {
  position: relative;
  width: 160rpx;
  height: 160rpx;
  margin-right: 30rpx;
  margin-bottom: 30rpx;
  flex-shrink: 0;
}

.related-notes-image {
  width: 100% !important;
  height: 100% !important;
  border-radius: 10rpx;
  display: block;
}

.related-notes-remove {
  position: absolute;
  top: -20rpx;
  right: -20rpx;
  width: 44rpx;
  height: 44rpx;
  line-height: 44rpx;
  border-radius: 50%;
  background-color: #F56C6C;
  color: #fff;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 32rpx;
  cursor: pointer;
  box-shadow: 0 2rpx 8rpx rgba(0, 0, 0, 0.2);
}

.related-notes-add {
  width: 160rpx;
  height: 160rpx;
  border: 2rpx dashed #ccc;
  border-radius: 10rpx;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: #999;
  cursor: pointer;
  background-color: #fafafa;
  margin-bottom: 30rpx;
  flex-shrink: 0;
  box-sizing: border-box;
}

.related-notes-add text {
  font-size: 28rpx;
  margin-top: 10rpx;
}

.related-notes-add::before {
  content: "+";
  font-size: 60rpx;
  line-height: 50rpx;
  color: #ccc;
}
</style>
